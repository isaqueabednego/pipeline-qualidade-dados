import sqlite3
from pathlib import Path
from src.models.cliente import Cliente
from src.models.pedido import Pedido
from src.utils.logger import obter_logger

logger = obter_logger(__name__)


class CarregadorSQLite:
    def __init__(self, caminho_banco: Path) -> None:
        self.caminho_banco = Path(caminho_banco)
        self.caminho_banco.parent.mkdir(parents=True, exist_ok=True)

    def _conectar(self) -> sqlite3.Connection:
        conexao = sqlite3.connect(self.caminho_banco)
        conexao.execute("PRAGMA foreign_keys = ON;")
        return conexao

    def criar_tabelas(self) -> None:
        ddl_clientes = """
        CREATE TABLE IF NOT EXISTS clientes (
            cliente_id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            data_cadastro TEXT NOT NULL
        );
        """
        ddl_pedidos = """
        CREATE TABLE IF NOT EXISTS pedidos (
            pedido_id TEXT PRIMARY KEY,
            cliente_id INTEGER NOT NULL,
            valor REAL NOT NULL CHECK (valor > 0),
            status TEXT NOT NULL,
            data_pedido TEXT NOT NULL,
            FOREIGN KEY (cliente_id) REFERENCES clientes (cliente_id)
        );
        """
        with self._conectar() as conn:
            conn.execute(ddl_clientes)
            conn.execute(ddl_pedidos)
        logger.info("Tabelas DDL verificadas/criadas com sucesso no SQLite.")

    def carregar_clientes(self, clientes: list[Cliente]) -> None:
        sql_upsert = """
        INSERT INTO clientes (cliente_id, nome, email, data_cadastro)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(cliente_id) DO UPDATE SET
            nome = excluded.nome,
            email = excluded.email,
            data_cadastro = excluded.data_cadastro;
        """
        dados = [(c.cliente_id, c.nome, c.email, c.data_cadastro) for c in clientes]
        with self._conectar() as conn:
            conn.executemany(sql_upsert, dados)
        logger.info(f"{len(dados)} clientes carregados/atualizados (Upsert).")

    def carregar_pedidos(self, pedidos: list[Pedido]) -> None:
        sql_upsert = """
        INSERT INTO pedidos (pedido_id, cliente_id, valor, status, data_pedido)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(pedido_id) DO UPDATE SET
            cliente_id = excluded.cliente_id,
            valor = excluded.valor,
            status = excluded.status,
            data_pedido = excluded.data_pedido;
        """
        dados = [(p.pedido_id, p.cliente_id, p.valor, p.status, p.data_pedido) for p in pedidos]
        with self._conectar() as conn:
            conn.executemany(sql_upsert, dados)
        logger.info(f"{len(dados)} pedidos carregados/atualizados (Upsert).")

    def consultar_resumo_vendas(self) -> list[tuple]:
        dql = """
        SELECT
            c.cliente_id,
            c.nome,
            COUNT(p.pedido_id) AS total_pedidos,
            ROUND(SUM(p.valor), 2) AS receita_total
        FROM clientes c
        LEFT JOIN pedidos p ON c.cliente_id = p.cliente_id
        GROUP BY c.cliente_id, c.nome
        ORDER BY receita_total DESC;
        """
        with self._conectar() as conn:
            return conn.execute(dql).fetchall()