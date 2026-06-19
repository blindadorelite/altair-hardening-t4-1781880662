"""Tests para el módulo estadisticas con pytest."""
import pytest
from estadisticas import (
    media,
    mediana,
    moda,
    varianza,
    desviacion_estandar,
    percentil,
)


# ── media ──────────────────────────────────────────────────────
def test_media_lista_normal():
    """Promedio de [1, 2, 3, 4, 5] debe ser 3.0."""
    assert media([1, 2, 3, 4, 5]) == 3.0


def test_media_lista_un_elemento():
    """Promedio de un solo elemento es ese mismo valor."""
    assert media([42]) == 42.0


def test_media_lista_vacia():
    """Lista vacía lanza ValueError."""
    with pytest.raises(ValueError, match="no puede estar vacía"):
        media([])


# ── mediana ────────────────────────────────────────────────────
def test_mediana_impar():
    """Mediana de lista impar: [3, 1, 2] → 2."""
    assert mediana([3, 1, 2]) == 2.0


def test_mediana_par():
    """Mediana de lista par: [1, 2, 3, 4] → (2+3)/2 = 2.5."""
    assert mediana([1, 2, 3, 4]) == 2.5


def test_mediana_lista_vacia():
    """Lista vacía lanza ValueError."""
    with pytest.raises(ValueError, match="no puede estar vacía"):
        mediana([])


# ── moda ───────────────────────────────────────────────────────
def test_moda_unica():
    """Moda de [1, 1, 2, 3] → 1."""
    assert moda([1, 1, 2, 3]) == 1


def test_moda_empate_menor():
    """Empate entre 1 y 3 → devuelve el menor: 1."""
    assert moda([1, 1, 3, 3, 5]) == 1


def test_moda_lista_vacia():
    """Lista vacía lanza ValueError."""
    with pytest.raises(ValueError, match="no puede estar vacía"):
        moda([])


# ── varianza ───────────────────────────────────────────────────
def test_varianza_constante():
    """Varianza de valores constantes es 0."""
    assert varianza([5, 5, 5, 5]) == 0.0


def test_varianza_normal():
    """Varianza poblacional de [1, 2, 3] → ((1+4+0)/3) = 0.666..."""
    resultado = varianza([1, 2, 3])
    assert resultado == pytest.approx(2 / 3)


# ── desviacion_estandar ────────────────────────────────────────
def test_desviacion_estandar_constante():
    """Desviación estándar de constantes es 0."""
    assert desviacion_estandar([7, 7, 7]) == 0.0


def test_desviacion_estandar_normal():
    """Desviación estándar de [1, 2, 3]."""
    resultado = desviacion_estandar([1, 2, 3])
    esperado = (2 / 3) ** 0.5
    assert resultado == pytest.approx(esperado)


# ── percentil ──────────────────────────────────────────────────
def test_percentil_50():
    """Percentil 50 debe coincidir con la mediana."""
    resultado = percentil([1, 2, 3, 4, 5], 50)
    assert resultado == mediana([1, 2, 3, 4, 5])


def test_percentil_0():
    """Percentil 0 debe ser el valor mínimo."""
    assert percentil([7, 2, 9, 1, 5], 0) == 1.0


def test_percentil_100():
    """Percentil 100 debe ser el valor máximo."""
    assert percentil([7, 2, 9, 1, 5], 100) == 9.0


def test_percentil_lista_vacia():
    """Lista vacía lanza ValueError."""
    with pytest.raises(ValueError, match="no puede estar vacía"):
        percentil([], 50)


def test_percentil_fuera_rango():
    """Percentil fuera de [0, 100] lanza ValueError."""
    with pytest.raises(ValueError, match="entre 0 y 100"):
        percentil([1, 2, 3], 101)


def test_percentil_interpolacion():
    """Percentil 25 de [1, 2, 3, 4, 5] con interpolación lineal."""
    resultado = percentil([1, 2, 3, 4, 5], 25)
    assert resultado == pytest.approx(2.0)
