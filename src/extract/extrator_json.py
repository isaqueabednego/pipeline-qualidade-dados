import json
from typing import Any
from src.extract.base import ExtratorBase


class ExtratorJSON(ExtratorBase):
    def extrair(self) -> list[dict[str, Any]]:
        self._validar_existencia()
        try:
            with open(self.caminho_arquivo, mode="r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
                if not isinstance(dados, list):
                    raise ValueError("O arquivo JSON deve conter uma lista de objetos na raiz.")
                return dados
        except (json.JSONDecodeError, UnicodeDecodeError) as erro:
            raise ValueError(f"Arquivo JSON corrompido ou encoding inválido ({self.caminho_arquivo}): {erro}")