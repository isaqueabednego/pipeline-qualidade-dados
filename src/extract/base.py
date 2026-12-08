from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class ExtratorBase(ABC):
    def __init__(self, caminho_arquivo: Path) -> None:
        self.caminho_arquivo = Path(caminho_arquivo)

    def _validar_existencia(self) -> None:
        if not self.caminho_arquivo.exists():
            raise FileNotFoundError(f"Arquivo não encontrado: {self.caminho_arquivo}")

    @abstractmethod
    def extrair(self) -> list[dict[str, Any]]:
        """Deve ser implementado pelas classes filhas para retornar lista de dicionários."""
        pass