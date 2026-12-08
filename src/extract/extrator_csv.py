import csv
from typing import Any
from src.extract.base import ExtratorBase


class ExtratorCSV(ExtratorBase):
    def __init__(self, caminho_arquivo, delimitador: str = ",") -> None:
        super().__init__(caminho_arquivo)
        self.delimitador = delimitador

    def extrair(self) -> list[dict[str, Any]]:
        self._validar_existencia()
        try:
            with open(self.caminho_arquivo, mode="r", encoding="utf-8") as arquivo:
                leitor = csv.DictReader(arquivo, delimiter=self.delimitador)
                return [dict(linha) for linha in leitor]
        except UnicodeDecodeError as erro:
            raise ValueError(f"Erro de encoding UTF-8 no CSV {self.caminho_arquivo}: {erro}")