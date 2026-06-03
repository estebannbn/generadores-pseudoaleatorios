def generar_cuadrados_medios(semilla, n):
    """
    Generador de Cuadrados Medios.
    
    Args:
        semilla (int): Valor inicial (X0) de D dígitos.
        n (int): Cantidad de números a generar.
        
    Returns:
        list: Lista de 'n' números pseudoaleatorios en el intervalo [0, 1).
    """
    numeros = []
    x = semilla
    
    # Determinar la cantidad de dígitos de la semilla
    num_digitos = len(str(semilla))
    
    # Asegurarnos de que el número de dígitos sea par para extraer el centro correctamente
    if num_digitos % 2 != 0:
        # Agregar un 0 a la izquierda si es impar, conceptualmente (simplemente consideramos num_digitos + 1)
        # o podemos exigir que la semilla tenga un número de dígitos válido.
        # Por simplicidad, tomaremos la longitud que tenga pero preferiblemente par.
        pass
        
    for _ in range(n):
        cuadrado = x ** 2
        # Convertir a cadena y rellenar con ceros a la izquierda si es necesario
        # para asegurar que tenga al menos 2*num_digitos
        cuadrado_str = str(cuadrado).zfill(2 * num_digitos)
        
        # Calcular los índices para extraer el centro
        inicio = (len(cuadrado_str) - num_digitos) // 2
        fin = inicio + num_digitos
        
        # Extraer el centro y convertir de nuevo a entero
        centro = int(cuadrado_str[inicio:fin])
        
        numeros.append(centro / (10 ** num_digitos))
        x = centro
        
    return numeros

if __name__ == "__main__":
    # Prueba rápida
    print(generar_cuadrados_medios(semilla=1234, n=10))
