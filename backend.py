from frontend import *
from base_serial import SerialWorker, listar_puertos


class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self, *args, **kwargs):
        QtWidgets.QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)

        # Navegación entre páginas
        self.btnDashboard.clicked.connect(self.changePageDashboard)
        self.btnSettings.clicked.connect(self.changePageSettings)

        # Botones del dashboard 
        self.btnLedON.clicked.connect(self.encenderLed)
        self.btnLedOFF.clicked.connect(self.apagarLed)

        # Página de Settings 
        # Llena el combobox con los puertos disponibles en el sistema
        for puerto in listar_puertos():
            self.comboBoxPuertos.addItem(puerto)

        self.pushButton_4.clicked.connect(self.conectarSerial)

        # SerialWorker se encarga de la conexión serial y la lectura periódica.
        # Le pasamos self.procesarDato como callback:
        # cada vez que llegue una línea, SerialWorker llamará a esa función
        self.serial = SerialWorker(callback=self.procesarDato)

    # Navegación
    def changePageDashboard(self):
        self.stackedWidget.setCurrentWidget(self.pageDashboard)

    def changePageSettings(self):
        self.stackedWidget.setCurrentWidget(self.pageSettings)

    # Conexión serial
    def conectarSerial(self):
        """Se llama al presionar 'Guardar' en Settings."""
        puerto = self.comboBoxPuertos.currentText()
        self.serial.conectar(puerto)

    # Recepción de datos
    def procesarDato(self, linea: str):
        """
        Recibe cada línea que manda el microcontrolador.

        Formato esperado: X:12.3,Y:4.5,Z:0.9
        Cambia este método si tu micro manda otro formato.
        """
        try:
            partes = linea.split(',')           # ['X:12.3', 'Y:4.5', 'Z:0.9']
            for parte in partes:
                clave, valor = parte.split(':') # 'X', '12.3'
                if clave == 'X':
                    self.lcdX.display(float(valor))
                elif clave == 'Y':
                    self.lcdY.display(float(valor))
                elif clave == 'Z':
                    self.lcdZ.display(float(valor))
        except ValueError:
            pass    # ignoramos líneas con formato inesperado

    # Envío de comandos al microcontrolador
    def encenderLed(self):
        self.serial.send('LED_ON')

    def apagarLed(self):
        self.serial.send('LED_OFF')

    # Cierre de la ventana

    def closeEvent(self, event):
        """Cierra el puerto serial al salir de la aplicación."""
        self.serial.desconectar()
        event.accept()


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    window = MainWindow()
    window.show()
    app.exec()
