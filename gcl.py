def generar_gcl(semilla, a, c, m, n):
    """
    Generador Congruencial Lineal (GCL).
    
    Args:
        semilla (int): Valor inicial (X0).
        a (int): Multiplicador.
        c (int): Incremento.
        m (int): Módulo.
        n (int): Cantidad de números a generar.
        
    Returns:
        list: Lista de 'n' números pseudoaleatorios en el intervalo [0, 1).
    """
    numeros = []
    x = semilla
    for _ in range(n):
        x = (a * x + c) % m
        numeros.append(x / m)
    return numeros

if __name__ == "__main__":
    # Prueba rápida
    print(generar_gcl(semilla=4, a=5, c=7, m=8, n=10))
