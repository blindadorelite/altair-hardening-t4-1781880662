"""
Módulo de funciones estadísticas puras.
Sin dependencias externas — solo la biblioteca estándar de Python.
"""

import math
from collections import Counter


def media(nums):
    """Calcula el promedio aritmético de una lista de números.

    Args:
        nums: Lista de números (int o float).

    Returns:
        float: El promedio aritmético.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not nums:
        raise ValueError("La lista no puede estar vacía")
    return sum(nums) / len(nums)


def mediana(nums):
    """Calcula la mediana de una lista de números.

    Para listas con cantidad par de elementos, devuelve el promedio
    de los dos valores centrales.

    Args:
        nums: Lista de números (int o float).

    Returns:
        float: La mediana.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not nums:
        raise ValueError("La lista no puede estar vacía")
    ordenados = sorted(nums)
    n = len(ordenados)
    mitad = n // 2
    if n % 2 == 1:
        return float(ordenados[mitad])
    else:
        return (ordenados[mitad - 1] + ordenados[mitad]) / 2.0


def moda(nums):
    """Calcula la moda de una lista de números.

    Si hay empate entre varias frecuencias, devuelve el valor
    numérico menor entre los empatados.

    Args:
        nums: Lista de números (int o float).

    Returns:
        int o float: El valor más frecuente (el menor en caso de empate).

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not nums:
        raise ValueError("La lista no puede estar vacía")
    frecuencias = Counter(nums)
    max_frec = max(frecuencias.values())
    # De los valores con frecuencia máxima, devolver el menor
    candidatos = [v for v, f in frecuencias.items() if f == max_frec]
    return min(candidatos)


def varianza(nums):
    """Calcula la varianza poblacional de una lista de números.

    Args:
        nums: Lista de números (int o float).

    Returns:
        float: La varianza poblacional.

    Raises:
        ValueError: Si la lista está vacía.
    """
    if not nums:
        raise ValueError("La lista no puede estar vacía")
    mu = media(nums)
    return sum((x - mu) ** 2 for x in nums) / len(nums)


def desviacion_estandar(nums):
    """Calcula la desviación estándar poblacional.

    Es la raíz cuadrada de la varianza poblacional.

    Args:
        nums: Lista de números (int o float).

    Returns:
        float: La desviación estándar.

    Raises:
        ValueError: Si la lista está vacía.
    """
    return math.sqrt(varianza(nums))


def percentil(nums, p):
    """Calcula el percentil p de una lista de números por interpolación lineal.

    Usa el método de interpolación lineal (similar a numpy.percentile
    con method='linear').

    Args:
        nums: Lista de números (int o float).
        p: Percentil a calcular (0 a 100).

    Returns:
        float: El valor del percentil p.

    Raises:
        ValueError: Si la lista está vacía o p está fuera de [0, 100].
    """
    if not nums:
        raise ValueError("La lista no puede estar vacía")
    if p < 0 or p > 100:
        raise ValueError("El percentil debe estar entre 0 y 100")

    ordenados = sorted(nums)
    n = len(ordenados)

    # Posición fraccional en el array ordenado
    pos = (p / 100.0) * (n - 1)
    idx_floor = int(pos)
    idx_ceil = min(idx_floor + 1, n - 1)
    fraccion = pos - idx_floor

    return ordenados[idx_floor] + fraccion * (ordenados[idx_ceil] - ordenados[idx_floor])
