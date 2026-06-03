import math
try:
    from scipy.stats import norm, chi2
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False
    print("Advertencia: scipy no está instalado. Algunos valores críticos exactos no se calcularán.")

def prueba_medias(numeros, alpha=0.05):
    """
    Prueba de Medias. Hipótesis nula: la media es 0.5.
    """
    n = len(numeros)
    if n == 0:
        return False, "N/A"
    
    media = sum(numeros) / n
    z = (media - 0.5) * math.sqrt(12 * n)
    
    if SCIPY_AVAILABLE:
        z_critico = norm.ppf(1 - alpha / 2)
    else:
        # Valor aproximado para alpha=0.05
        z_critico = 1.96 if alpha == 0.05 else 2.58
        
    pasa = abs(z) < z_critico
    
    resultado = {
        "media": media,
        "z": z,
        "z_critico": z_critico,
        "pasa": pasa,
        "mensaje": f"PASA (Z={z:.4f} < Zcrit={z_critico:.4f})" if pasa else f"REPRUEBA (Z={z:.4f} > Zcrit={z_critico:.4f})"
    }
    return resultado

def prueba_varianza(numeros, alpha=0.05):
    """
    Prueba de Varianza. Hipótesis nula: la varianza es 1/12.
    """
    n = len(numeros)
    if n <= 1:
        return False, "N/A"
        
    media = sum(numeros) / n
    varianza = sum((x - media)**2 for x in numeros) / (n - 1)
    
    chi_cuadrada = 12 * (n - 1) * varianza
    
    if SCIPY_AVAILABLE:
        chi_critico_inf = chi2.ppf(alpha / 2, n - 1)
        chi_critico_sup = chi2.ppf(1 - alpha / 2, n - 1)
    else:
        # Aproximación de Wilson-Hilferty para Chi-Cuadrada grande (n>30)
        z_inf = -1.96 if alpha == 0.05 else -2.58
        z_sup = 1.96 if alpha == 0.05 else 2.58
        df = n - 1
        chi_critico_inf = df * (1 - 2/(9*df) + z_inf * math.sqrt(2/(9*df)))**3
        chi_critico_sup = df * (1 - 2/(9*df) + z_sup * math.sqrt(2/(9*df)))**3
        
    pasa = chi_critico_inf < chi_cuadrada < chi_critico_sup
    
    resultado = {
        "varianza": varianza,
        "chi_cuadrada": chi_cuadrada,
        "intervalo": (chi_critico_inf, chi_critico_sup),
        "pasa": pasa,
        "mensaje": f"PASA ({chi_critico_inf:.2f} < X2={chi_cuadrada:.2f} < {chi_critico_sup:.2f})" if pasa else f"REPRUEBA (X2={chi_cuadrada:.2f} fuera del intervalo)"
    }
    return resultado

def prueba_uniformidad(numeros, alpha=0.05, k=10):
    """
    Prueba de Uniformidad (Chi-Cuadrada). Hipótesis nula: los números se distribuyen U(0,1).
    """
    n = len(numeros)
    if n == 0:
        return False, "N/A"
        
    # k es el número de intervalos (clases)
    frecuencias = [0] * k
    for x in numeros:
        idx = int(x * k)
        if idx == k: # Caso borde para x=1.0 (aunque [0,1) no debería incluirlo)
            idx = k - 1
        frecuencias[idx] += 1
        
    esperado = n / k
    chi_cuadrada = sum(((obs - esperado)**2) / esperado for obs in frecuencias)
    df = k - 1
    
    if SCIPY_AVAILABLE:
        chi_critico = chi2.ppf(1 - alpha, df)
    else:
        # Valores críticos para k=10 (df=9) y alpha=0.05 -> 16.919
        if k == 10 and alpha == 0.05:
            chi_critico = 16.919
        else:
            # Aproximación burda si no hay scipy
            z = 1.645 if alpha == 0.05 else 2.33
            chi_critico = df * (1 - 2/(9*df) + z * math.sqrt(2/(9*df)))**3

    pasa = chi_cuadrada < chi_critico
    
    resultado = {
        "chi_cuadrada": chi_cuadrada,
        "chi_critico": chi_critico,
        "pasa": pasa,
        "mensaje": f"PASA (X2={chi_cuadrada:.2f} < {chi_critico:.2f})" if pasa else f"REPRUEBA (X2={chi_cuadrada:.2f} >= {chi_critico:.2f})"
    }
    return resultado

def prueba_corridas(numeros, alpha=0.05):
    """
    Prueba de Corridas (Independencia). Cuenta rachas ascendentes y descendentes.
    """
    n = len(numeros)
    if n <= 1:
        return False, "N/A"
        
    corridas = 1
    # 1 para arriba, -1 para abajo, 0 inicial
    estado_actual = 0 
    
    for i in range(1, n):
        if numeros[i] > numeros[i-1]:
            nuevo_estado = 1
        elif numeros[i] < numeros[i-1]:
            nuevo_estado = -1
        else:
            nuevo_estado = estado_actual
            
        if estado_actual != 0 and nuevo_estado != estado_actual:
            corridas += 1
            
        estado_actual = nuevo_estado if nuevo_estado != 0 else estado_actual
        
    media_esperada = (2 * n - 1) / 3
    varianza_esperada = (16 * n - 29) / 90
    
    z = (corridas - media_esperada) / math.sqrt(varianza_esperada)
    
    if SCIPY_AVAILABLE:
        z_critico = norm.ppf(1 - alpha / 2)
    else:
        z_critico = 1.96 if alpha == 0.05 else 2.58
        
    pasa = abs(z) < z_critico
    
    resultado = {
        "corridas": corridas,
        "z": z,
        "z_critico": z_critico,
        "pasa": pasa,
        "mensaje": f"PASA (Z={z:.4f} < Zcrit={z_critico:.4f})" if pasa else f"REPRUEBA (Z={z:.4f} > Zcrit={z_critico:.4f})"
    }
    return resultado
