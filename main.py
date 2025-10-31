import os  # Importa el módulo para manejo de archivos y directorios
from rembg import remove  # Importa la función para quitar el fondo de imágenes

os.makedirs('output', exist_ok=True)  # Crea la carpeta 'output' si no existe
exts = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp', '.gif'}  # Extensiones de imágenes soportadas
for fn in os.listdir('.'):  # Recorre los archivos del directorio actual
    if os.path.splitext(fn)[1].lower() in exts and os.path.isfile(fn):  # Si el archivo es imagen soportada
        with open(fn, 'rb') as f:  # Abre la imagen en modo binario
            img_bytes = f.read()  # Lee los bytes de la imagen
        result = remove(img_bytes)  # Quita el fondo usando rembg
        outpath = os.path.join('output', os.path.splitext(fn)[0] + '.png')  # Ruta de salida en 'output'
        with open(outpath, 'wb') as out:  # Abre el archivo de salida en modo binario
            out.write(result)  # Escribe la imagen procesada
        print('Procesado:', fn)  # Muestra qué archivo se procesó
print('Listo. Imágenes procesadas en la carpeta output.')  # Mensaje final