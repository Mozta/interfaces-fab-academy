"""
base_serial.py — Clase para comunicación serial con microcontroladores.

Uso básico en backend.py:
    from base_serial import SerialWorker, listar_puertos

    self.serial = SerialWorker()
    self.serial.conectar('/dev/ttyUSB0')   # Mac/Linux
    # self.serial.conectar('COM3')         # Windows
"""

import serial
import serial.tools.list_ports
from PyQt6.QtCore import QTimer


class SerialWorker:
    """
    Maneja la conexión con el microcontrolador.

    Usa un QTimer para revisar periódicamente si llegaron datos,
    sin bloquear la interfaz gráfica.
    """

    def __init__(self, callback, baudrate=115200):
        """
        Parámetros:
            callback  — función que se llamará cada vez que llegue una línea
                        (normalmente un método de MainWindow en backend.py)
            baudrate  — velocidad de comunicación, debe coincidir con el micro
        """
        self.ser = None             # aquí se guardará la conexión serial
        self.callback = callback    # función a llamar con cada dato recibido
        self.baudrate = baudrate

        # El timer llama a self._leer() cada 100ms
        self.timer = QTimer()
        self.timer.timeout.connect(self._leer)

    def conectar(self, puerto: str):
        """
        Abre el puerto serial e inicia la lectura periódica.

        Parámetros:
            puerto — nombre del puerto, ej. '/dev/ttyUSB0' o 'COM3'
        """
        try:
            self.ser = serial.Serial(puerto, self.baudrate, timeout=1)
            self.timer.start(100)   # revisa cada 100 milisegundos
            return True
        except serial.SerialException as e:
            print(f"Error al conectar {puerto}: {e}")
            return False

    def desconectar(self):
        """Detiene la lectura y cierra el puerto."""
        self.timer.stop()
        if self.ser and self.ser.is_open:
            self.ser.close()

    def send(self, mensaje: str):
        """
        Envía un comando al microcontrolador.

        En Arduino se recibe con: Serial.readStringUntil('\\n')
        """
        if self.ser and self.ser.is_open:
            self.ser.write((mensaje + '\n').encode('utf-8'))

    def _leer(self):
        """
        Se ejecuta cada 100ms gracias al QTimer.
        Si llegaron bytes, lee una línea y llama al callback.
        """
        try:
            if self.ser and self.ser.in_waiting:
                linea = self.ser.readline().decode('utf-8').rstrip()
                if linea:
                    self.callback(linea)
        except serial.SerialException as e:
            print(f"Error de lectura: {e}")
            self.desconectar()


def listar_puertos() -> list:
    """
    Retorna una lista con los puertos seriales disponibles en el sistema.

    Ejemplo de uso:
        for puerto in listar_puertos():
            print(puerto)   # '/dev/ttyUSB0', '/dev/ttyACM0', etc.
    """
    puertos = serial.tools.list_ports.comports()
    return [p.device for p in puertos]
