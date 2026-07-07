import pytest

from media import calcular_media


def test_calcular_media_com_valores():
    assert calcular_media([10, 20, 30, 40]) == 25


def test_calcular_media_com_um_valor():
    assert calcular_media([5]) == 5


def test_calcular_media_lista_vazia_levanta_erro():
    with pytest.raises(ValueError):
        calcular_media([])
