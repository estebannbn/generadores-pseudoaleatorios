# Generadores Pseudoaleatorios y Pruebas de Calidad

Este proyecto implementa dos algoritmos clásicos para la generación de números pseudoaleatorios y los evalúa estadísticamente y visualmente para comparar su calidad. Fue diseñado como una herramienta educativa y de simulación.

## Generadores Incluidos

1. **Generador Congruencial Lineal (GCL)**: Un generador de alta eficiencia que utiliza la relación de recurrencia $X_{n+1} = (aX_n + c) \pmod m$. Suele tener excelentes propiedades estadísticas si se eligen parámetros adecuados.
2. **Generador de Cuadrados Medios**: Un algoritmo histórico propuesto por John von Neumann que toma el centro del cuadrado de la semilla anterior. Se incluye principalmente para propósitos pedagógicos, ya que tiende a degenerar en ciclos cortos rápidamente.
3. **Generador Nativo de Python (Módulo `random`)**: Implementación basada en el algoritmo Mersenne Twister, incluida por defecto en el lenguaje. Se utiliza como generador de control (baseline) para comparar la calidad de los otros métodos implementados manualmente.

## Pruebas de Calidad Implementadas

El sistema somete a cada generador a 4 pruebas estadísticas rigurosas ($\alpha = 0.05$):

* **Prueba de Medias**: Verifica que el valor esperado de los números generados sea cercano a $0.5$.
* **Prueba de Varianza**: Verifica que la varianza sea congruente con $1/12$.
* **Prueba de Uniformidad (Chi-Cuadrada)**: Evalúa si los números se distribuyen de manera uniforme en todo el intervalo $[0, 1)$.
* **Prueba de Independencia (Corridas)**: Analiza secuencias crecientes y decrecientes para detectar correlación o patrones.

Adicionalmente, el proyecto genera un **Gráfico de Ruido Blanco (2D)**. Transforma los números generados en píxeles, permitiendo una evaluación visual inmediata para detectar patrones (hiperplanos o estrías).

## Estructura del Proyecto

* `index.py`: Script principal que orquesta la generación, las pruebas matemáticas y el renderizado visual.
* `gcl.py` y `cuadrados_medios.py`: Lógica matemática de cada generador.
* `pruebas.py`: Implementación de los test estadísticos. Detecta automáticamente si `scipy` está presente; en caso de que no, utiliza aproximaciones matemáticas robustas, permitiendo su ejecución nativa.
* `graficar.py`: Utiliza `Pillow` para renderizar el ruido en imágenes y visualizarlas.
* `requirements.txt`: Dependencias del proyecto.

## Requisitos e Instalación

Para que el programa corra correctamente y genere las ventanas emergentes visuales, necesitas tener **Python 3** instalado y la librería `pillow`.

**1. Clonar el repositorio y entrar a la carpeta**
```bash
cd generadores-pseudoaleatorios
```

**2. Crear un entorno virtual (Recomendado)**
```bash
# En Windows
python -m venv .venv
.venv\\Scripts\\activate

# En macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

**3. Instalar dependencias**
```bash
pip install -r requirements.txt
```

## Ejecución

Simplemente corre el orquestador principal:

```bash
python index.py
```

Al hacerlo, la consola te arrojará los estadísticos exactos de las pruebas de Medias, Varianza, Chi-Cuadrada y Corridas. Finalmente, **se abrirá una ventana emergente** en tu visor de imágenes por defecto comparando visualmente la entropía de ambos generadores.
