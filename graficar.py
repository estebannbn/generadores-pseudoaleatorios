from PIL import Image, ImageDraw
import math

def generar_imagen_ruido(numeros, nombre_archivo):
    """ 
    Genera una imagen en escala de grises (ruido blanco) a partir de una lista
    de números pseudoaleatorios en el intervalo [0, 1).
    """
    n = len(numeros)
    lado = int(math.sqrt(n))
    
    # Tomamos solo la cantidad exacta para formar un cuadrado perfecto
    numeros_cuadrado = numeros[:lado*lado]
    
    # Creamos una imagen en modo 'L' (escala de grises de 8 bits)
    img = Image.new('L', (lado, lado))
    
    # Mapeamos [0, 1) a enteros de 0 a 255
    pixeles = [int(x * 255) for x in numeros_cuadrado]
    
    # Colocamos los pixeles en la imagen
    img.putdata(pixeles)
    
    # Guardamos la imagen
    img.save(nombre_archivo)
    print(f"Imagen guardada: {nombre_archivo} ({lado}x{lado} píxeles)")

def mostrar_comparacion_visual(imagenes_info):
    """
    imagenes_info: lista de tuplas (ruta_imagen, titulo)
    Abre las imágenes generadas, las concatena una al lado de la otra
    y abre la imagen resultante en una ventana emergente.
    """
    imgs = [Image.open(info[0]) for info in imagenes_info]
    
    w, h = imgs[0].size
    n_imgs = len(imgs)
    
    # Crear un lienzo en blanco ancho total + márgenes, con espacio arriba para el título
    ancho_total = w * n_imgs + 20 * (n_imgs - 1)
    img_comparacion = Image.new('RGB', (ancho_total, h + 40), color='white')
    
    draw = ImageDraw.Draw(img_comparacion)
    
    for i, (img, info) in enumerate(zip(imgs, imagenes_info)):
        x_offset = i * (w + 20)
        img_comparacion.paste(img.convert('RGB'), (x_offset, 40))
        titulo = info[1]
        # Dibujar etiquetas básicas
        draw.text((x_offset + w // 2 - len(titulo)*3, 10), titulo, fill='black')
    
    print("Abriendo ventana emergente con la comparación visual...")
    img_comparacion.show(title="Comparación Visual")
