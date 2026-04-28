# Interfaz de control — FabAcademy

Ejemplo de interfaz gráfica en Python para comunicarse con un microcontrolador via serial. Muestra los datos de un sensor en un dashboard con pantallas LCD y permite enviar comandos al micro con botones.

## Requisitos

- Python 3.11+

## Instalación

**1. Crea el entorno virtual** (solo la primera vez):

```bash
python -m venv venv
```

**2. Actívalo:**

```bash
# Mac / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

> Sabrás que está activo porque aparece `(venv)` al inicio de la línea en la terminal.

**3. Instala las dependencias:**

```bash
pip install -r requirements.txt
```

## Cómo ejecutar

Con el entorno virtual activo:

```bash
python backend.py
```

1. Ve a la página **Settings** y selecciona el puerto serial de tu microcontrolador en el menú desplegable.
2. Presiona **Guardar** para conectar.
3. Regresa al **Dashboard** para ver los datos en tiempo real.

## Diagrama del proceso de conversión

```mermaid
flowchart LR
    QD["Qt Designer\n(.ui visual)"]
    UI["interfaz.ui\n(XML)"]
    CMD["pyuic6\ninterfaz.ui -o frontend.py"]
    FE["frontend.py\n(código Python auto-generado)"]
    BE["backend.py\n(lógica de la app)"]
    APP["Aplicación PyQt6"]

    QD -->|diseña y guarda| UI
    UI -->|entrada| CMD
    CMD -->|genera| FE
    FE -->|importado por| BE
    BE -->|ejecuta| APP
```

## Estructura de archivos

| Archivo | Descripción |
|---|---|
| `interfaz.ui` | Diseño visual (editar con Qt Designer) |
| `frontend.py` | Generado automáticamente desde `interfaz.ui` — no editar |
| `backend.py` | Lógica de la aplicación — aquí va tu código |
| `base_serial.py` | Clase que maneja la conexión serial |

> Para modificar la interfaz visual, abre `interfaz.ui` en Qt Designer y luego regenera `frontend.py` con:
> ```bash
> pyuic6 interfaz.ui -o frontend.py
> ```

## Formato de datos esperado

El microcontrolador debe enviar una línea de texto por cada lectura, con el siguiente formato:

```
X:12.3,Y:4.5,Z:0.9
```

Ejemplo en Arduino:

```cpp
void loop() {
    float x = imu.getX();
    float y = imu.getY();
    float z = imu.getZ();

    Serial.print("X:"); Serial.print(x);
    Serial.print(",Y:"); Serial.print(y);
    Serial.print(",Z:"); Serial.println(z);

    delay(100);
}
```

## Cómo adaptarlo a tu sensor

Los cambios que necesitas hacer están todos en `backend.py`:

**1. Cambia el formato del mensaje** en `procesarDato()` según lo que mande tu sensor:

```python
def procesarDato(self, linea: str):
    # Aquí parseas el mensaje de tu microcontrolador
    # y actualizas los widgets de la interfaz
```

**2. Cambia los comandos** que se envían en `encenderLed()` / `apagarLed()` por los que necesite tu proyecto:

```python
def encenderLed(self):
    self.serial.send('MI_COMANDO')
```

**3. La velocidad** de comunicación (baudrate) se define al crear el `SerialWorker` en `__init__`:

```python
self.serial = SerialWorker(callback=self.procesarDato, baudrate=115200)
```

Debe coincidir con la que configures en tu microcontrolador (`Serial.begin(115200)`).

## Licencia

MIT License — Copyright (c) 2026 Rafael Pérez Aguirre

Se permite el uso, copia, modificación y distribución de este software de forma libre, con o sin fines comerciales, siempre que se conserve este aviso de copyright.
