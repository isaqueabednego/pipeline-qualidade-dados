import pytest
from src.models.cliente import Cliente
from src.models.pedido import Pedido


def test_cliente_valido_normaliza_espacos_e_email() -> None:
    cliente = Cliente(1, "  Ana Silva  ", "ANA@EMAIL.COM ", "2026-10-01")
    assert cliente.nome == "Ana Silva"
    assert cliente.email == "ana@email.com"


def test_cliente_email_invalido_dispara_erro() -> None:
    with pytest.raises(ValueError, match="E-mail inválido"):
        Cliente(2, "Carlos", "carlosemail.com", "2026-10-01")


def test_cliente_data_fora_padrao_iso_dispara_erro() -> None:
    with pytest.raises(ValueError, match="YYYY-MM-DD"):
        Cliente(3, "Pedro", "pedro@email.com", "15/10/2026")


def test_pedido_valor_negativo_ou_zero_dispara_erro() -> None:
    with pytest.raises(ValueError, match="maior que zero"):
        Pedido("PED-10", 1, -50.0, "APROVADO", "2026-11-18")


def test_pedido_orfao_sem_cliente_dispara_erro() -> None:
    with pytest.raises(ValueError, match="Pedido órfão"):
        Pedido("PED-11", None, 100.0, "APROVADO", "2026-11-18")