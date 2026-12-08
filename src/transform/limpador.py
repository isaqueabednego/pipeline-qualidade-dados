import csv
from pathlib import Path
from typing import Any
from src.models.cliente import Cliente
from src.models.pedido import Pedido
from src.utils.logger import obter_logger

logger = obter_logger(__name__)


def transformar_clientes(registros_brutos: list[dict[str, Any]]) -> tuple[list[Cliente], list[dict[str, Any]]]:
    validos: list[Cliente] = []
    quarentena: list[dict[str, Any]] = []
    ids_vistos: set[int] = set()

    for linha in registros_brutos:
        try:
            cliente = Cliente(
                cliente_id=linha.get("cliente_id", 0),
                nome=linha.get("nome", ""),
                email=linha.get("email", ""),
                data_cadastro=linha.get("data_cadastro", ""),
            )
            if cliente.cliente_id in ids_vistos:
                raise ValueError(f"Duplicidade no lote: cliente_id={cliente.cliente_id} já processado.")

            ids_vistos.add(cliente.cliente_id)
            validos.append(cliente)
        except (ValueError, TypeError) as erro:
            logger.warning(f"Cliente rejeitado -> {erro} | Dado: {linha}")
            quarentena.append({"entidade": "cliente", "motivo_erro": str(erro), "dado_bruto": str(linha)})

    logger.info(f"Clientes processados: {len(validos)} válidos | {len(quarentena)} em quarentena.")
    return validos, quarentena


def transformar_pedidos(registros_brutos: list[dict[str, Any]]) -> tuple[list[Pedido], list[dict[str, Any]]]:
    validos: list[Pedido] = []
    quarentena: list[dict[str, Any]] = []
    ids_vistos: set[str] = set()

    for linha in registros_brutos:
        try:
            pedido = Pedido(
                pedido_id=linha.get("pedido_id", ""),
                cliente_id=linha.get("cliente_id"),
                valor=linha.get("valor", 0.0),
                status=linha.get("status", ""),
                data_pedido=linha.get("data_pedido", ""),
            )
            if pedido.pedido_id in ids_vistos:
                raise ValueError(f"Duplicidade no lote: pedido_id={pedido.pedido_id} já processado.")

            ids_vistos.add(pedido.pedido_id)
            validos.append(pedido)
        except (ValueError, TypeError) as erro:
            logger.warning(f"Pedido rejeitado -> {erro} | Dado: {linha}")
            quarentena.append({"entidade": "pedido", "motivo_erro": str(erro), "dado_bruto": str(linha)})

    logger.info(f"Pedidos processados: {len(validos)} válidos | {len(quarentena)} em quarentena.")
    return validos, quarentena


def salvar_quarentena(erros: list[dict[str, Any]], caminho_saida: Path) -> None:
    if not erros:
        return
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho_saida, mode="w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=["entidade", "motivo_erro", "dado_bruto"])
        escritor.writeheader()
        escritor.writerows(erros)
    logger.info(f"Arquivo de quarentena gerado em: {caminho_saida}")