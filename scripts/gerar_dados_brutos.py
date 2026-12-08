import csv
import json
from pathlib import Path

DIRETORIO_RAW = Path(__file__).resolve().parent.parent / "data" / "raw"


def gerar_clientes_csv(caminho: Path) -> None:
    cabecalho = ["cliente_id", "nome", "email", "data_cadastro"]
    registros = [
        ["1", "Ana Silva", "ana.silva@email.com", "2026-10-01"],
        ["2", "Carlos Souza", "carlos.souza@provedor.com.br", "2026-10-05"],
        ["3", "Mariana Costa", "mariana.costa.email.com", "2026-10-10"],
        ["4", "   ", "joao@email.com", "2026-10-12"],
        ["1", "Ana Silva", "ana.silva@email.com", "2026-10-01"],
        ["5", "Pedro Alves", "pedro@email.com", "15/10/2026"],
    ]
    with open(caminho, mode="w", encoding="utf-8", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerow(cabecalho)
        escritor.writerows(registros)


def gerar_pedidos_json(caminho: Path) -> None:
    pedidos = [
        {"pedido_id": "PED-1001", "cliente_id": 1, "valor": 250.50, "status": "APROVADO", "data_pedido": "2026-11-18"},
        {"pedido_id": "PED-1002", "cliente_id": 2, "valor": 89.90, "status": "PENDENTE", "data_pedido": "2026-11-18"},
        {"pedido_id": "PED-1003", "cliente_id": 1, "valor": -45.00, "status": "APROVADO", "data_pedido": "2026-11-18"},
        {"pedido_id": "PED-1004", "cliente_id": 2, "valor": 0.0, "status": "CANCELADO", "data_pedido": "2026-11-18"},
        {"pedido_id": "PED-1005", "cliente_id": 1, "valor": 120.00, "status": "APROVADO", "data_pedido": "2026-13-45"},
        {"pedido_id": "PED-1001", "cliente_id": 1, "valor": 250.50, "status": "APROVADO", "data_pedido": "2026-11-18"},
        {"pedido_id": "PED-1006", "cliente_id": None, "valor": 310.00, "status": "APROVADO", "data_pedido": "2026-11-18"},
    ]
    with open(caminho, mode="w", encoding="utf-8") as f:
        json.dump(pedidos, f, indent=4, ensure_ascii=False)


def main() -> None:
    DIRETORIO_RAW.mkdir(parents=True, exist_ok=True)
    gerar_clientes_csv(DIRETORIO_RAW / "clientes_2026_11_18.csv")
    gerar_pedidos_json(DIRETORIO_RAW / "pedidos_2026_11_18.json")
    print("Dados gerados em data/raw/")


if __name__ == "__main__":
    main()