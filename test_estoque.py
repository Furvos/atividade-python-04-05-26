import pytest

from estoque import retirar_item, retirar_item_corrigido

def test_retirada_maior_que_estoque():
    estoque = {"caneta": 3}
    resultado = retirar_item(estoque, "caneta", 5)

    assert resultado["caneta"] < 0

def test_nao_permite_estoque_negativo():
    estoque = {"caneta": 3}

    with pytest.raises(ValueError):
        retirar_item_corrigido(estoque, "caneta", 5)