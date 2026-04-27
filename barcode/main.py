# Primero debes instalar la librería necesaria desde la terminal:
# pip install python-barcode

# Importamos la clase EAN13, que sirve para generar códigos de barras tipo EAN-13
from barcode import EAN13

# Importamos ImageWriter, que permite guardar el código de barras como imagen (PNG)
from barcode.writer import ImageWriter

# Abrimos (o creamos) un archivo llamado 'codigo_barras.png' en modo escritura binaria ('wb')
# Esto es necesario porque vamos a guardar una imagen
with open('codigo_barras.png', 'wb') as f:
    
    # Creamos un código de barras tipo EAN13 con el número '123456789102'
    # IMPORTANTE: EAN13 requiere 12 dígitos, el 13° se calcula automáticamente (dígito de control)
    
    # writer=ImageWriter() indica que queremos generar una imagen (PNG)
    
    # .write(f) escribe (guarda) la imagen del código de barras en el archivo abierto 'f'
    EAN13('123456789102', writer=ImageWriter()).write(f)