from pathlib import Path
from src.extract.extrator_csv import ExtratorCSV
from src.extract.extrator_json import ExtratorJSON
from src.transform.limpador import transformar_clientes, transformar_pedidos, salvar_quarentena
from src.load.carregador_sqlite import CarregadorSQLite
from src.utils.logger import obter_logger

logger = obter_logger("pipeline_principal")


def executar_pipeline() -> None:
    logger.info("=== INICIANDO PIPELINE DE INGESTÃO E QUALIDADE DE DADOS ===")

    # 1. EXTRACT
    brutos_clientes = ExtratorCSV(Path("data/raw/clientes_2026_11_18.csv")).extrair()
    brutos_pedidos = ExtratorJSON(Path("data/raw/pedidos_2026_11_18.json")).extrair()

    # 2. TRANSFORM & QUARENTENA
    clientes_validos, erros_clientes = transformar_clientes(brutos_clientes)
    pedidos_validos, erros_pedidos = transformar_pedidos(brutos_pedidos)
    salvar_quarentena(erros_clientes + erros_pedidos, Path("data/quarantine/erros_quarentena.csv"))

    # 3. LOAD (IDEMPOTENTE)
    carregador = CarregadorSQLite(Path("data/database/ecommerce.db"))
    carregador.criar_tabelas()
    carregador.carregar_clientes(clientes_validos)
    carregador.carregar_pedidos(pedidos_validos)

    # 4. VALIDAÇÃO ANALÍTICA (DQL)
    resumo = carregador.consultar_resumo_vendas()
    logger.info("=== RESUMO ANALÍTICO NO BANCO (CLIENTE | PEDIDOS | RECEITA) ===")
    for linha in resumo:
        logger.info(f"ID={linha[0]} | {linha[1]} | Pedidos={linha[2]} | Total=R$ {linha[3]}")


if __name__ == "__main__":
    executar_pipeline()