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

def mostrar_comparacion_visual(img1_path, img2_path):
    """
    Abre las dos imágenes generadas, las concatena una al lado de la otra
    y abre la imagen resultante en una ventana emergente.
    """
    img1 = Image.open(img1_path)
    img2 = Image.open(img2_path)
    
    w, h = img1.size
    
    # Crear un lienzo en blanco el doble de ancho + margen, con algo de espacio arriba para el título
    img_comparacion = Image.new('RGB', (w * 2 + 20, h + 40), color='white')
    
    # Pegar las imágenes (convertidas a RGB para no tener problemas de paleta)
    img_comparacion.paste(img1.convert('RGB'), (0, 40))
    img_comparacion.paste(img2.convert('RGB'), (w + 20, 40))
    
    # Dibujar etiquetas básicas
    draw = ImageDraw.Draw(img_comparacion)
    # PIL usa la fuente predeterminada del sistema, que es pequeña, pero sirve para etiquetar
    draw.text((w // 2 - 15, 10), "GCL", fill='black')
    draw.text((w + 20 + w // 2 - 50, 10), "Cuadrados Medios", fill='black')
    
    print("Abriendo ventana emergente con la comparación visual...")
    img_comparacion.show(title="Comparación Visual")
