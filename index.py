import random
from gcl import generar_gcl
from cuadrados_medios import generar_cuadrados_medios
from pruebas import prueba_medias, prueba_varianza, prueba_uniformidad, prueba_corridas
from graficar import generar_imagen_ruido, mostrar_comparacion_visual

def mostrar_resultados_pruebas(nombre_generador, numeros):
    print(f"\n{'='*50}")
    print(f"RESULTADOS PARA: {nombre_generador.upper()}")
    print(f"Cantidad de números generados: {len(numeros)}")
    print(f"{'='*50}")
    
    print("\n1. Prueba de Medias:")
    res_medias = prueba_medias(numeros)
    if isinstance(res_medias, tuple) and res_medias[0] is False:
        print("   No aplicable.")
    else:
        print(f"   Media obtenida: {res_medias['media']:.4f}")
        print(f"   Estadístico Z : {res_medias['z']:.4f}")
        print(f"   Resultado     : {res_medias['mensaje']}")

    print("\n2. Prueba de Varianza:")
    res_var = prueba_varianza(numeros)
    if isinstance(res_var, tuple) and res_var[0] is False:
        print("   No aplicable.")
    else:
        print(f"   Varianza obtenida: {res_var['varianza']:.4f}")
        print(f"   Estadístico X2   : {res_var['chi_cuadrada']:.4f}")
        print(f"   Resultado        : {res_var['mensaje']}")

    print("\n3. Prueba de Uniformidad (Chi-Cuadrada):")
    res_uni = prueba_uniformidad(numeros)
    if isinstance(res_uni, tuple) and res_uni[0] is False:
        print("   No aplicable.")
    else:
        print(f"   Estadístico X2: {res_uni['chi_cuadrada']:.4f}")
        print(f"   Resultado     : {res_uni['mensaje']}")

    print("\n4. Prueba de Corridas (Independencia):")
    res_corr = prueba_corridas(numeros)
    if isinstance(res_corr, tuple) and res_corr[0] is False:
        print("   No aplicable.")
    else:
        print(f"   Corridas obtenidas: {res_corr['corridas']}")
        print(f"   Estadístico Z     : {res_corr['z']:.4f}")
        print(f"   Resultado         : {res_corr['mensaje']}")
    
    print(f"{'='*50}\n")


def main():
    N = 40000  # Aumentamos N para generar una imagen de 200x200 píxeles
    
    # --- Generador Congruencial Lineal ---
    # Parámetros comunes de ejemplo (ej. glibc usa m=2^31, a=1103515245, c=12345)
    # Aquí usamos parámetros más simples pero decentes
    m = 2**31 - 1
    a = 16807
    c = 0  # GCM, pero es un caso especial de GCL
    semilla_gcl = 123456789
    
    print(f"Generando {N} números con Generador Congruencial Lineal...")
    numeros_gcl = generar_gcl(semilla=semilla_gcl, a=a, c=c, m=m, n=N)
    
    # --- Generador de Cuadrados Medios ---
    # Nota: Cuadrados medios requiere una buena semilla y suele degenerar rápido.
    # Usaremos una semilla de 4 dígitos.
    semilla_cm = 8642
    print(f"Generando {N} números con Generador de Cuadrados Medios...")
    numeros_cm = generar_cuadrados_medios(semilla=semilla_cm, n=N)
    
    # --- Generador Nativo de Python (Mersenne Twister) ---
    print(f"Generando {N} números con Generador Nativo de Python...")
    numeros_nativo = [random.random() for _ in range(N)]
    
    # Mostrar resultados
    mostrar_resultados_pruebas("Generador Congruencial Lineal", numeros_gcl)
    mostrar_resultados_pruebas("Generador de Cuadrados Medios", numeros_cm)
    mostrar_resultados_pruebas("Generador Nativo de Python", numeros_nativo)
    
    # Generar imágenes
    print("Generando imágenes de ruido para comparación visual...")
    generar_imagen_ruido(numeros_gcl, 'gcl_ruido.png')
    generar_imagen_ruido(numeros_cm, 'cm_ruido.png')
    generar_imagen_ruido(numeros_nativo, 'nativo_ruido.png')
    
    # Mostrar la ventana emergente con todas juntas
    imagenes_comparacion = [
        ('gcl_ruido.png', 'GCL'),
        ('cm_ruido.png', 'Cuadrados Medios'),
        ('nativo_ruido.png', 'Nativo Python')
    ]
    mostrar_comparacion_visual(imagenes_comparacion)

if __name__ == "__main__":
    main()
