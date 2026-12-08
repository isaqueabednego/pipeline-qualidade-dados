from dataclasses import dataclass
from datetime import datetime


@dataclass
class Cliente:
    cliente_id: int
    nome: str
    email: str
    data_cadastro: str

    def __post_init__(self) -> None:
        self.cliente_id = int(self.cliente_id)
        if self.cliente_id <= 0:
            raise ValueError("cliente_id deve ser um número positivo.")

        self.nome = self.nome.strip()
        if not self.nome:
            raise ValueError("Nome do cliente não pode ser vazio.")

        self.email = self.email.strip().lower()
        if "@" not in self.email or "." not in self.email.split("@")[-1]:
            raise ValueError(f"E-mail inválido: '{self.email}'.")

        self._validar_data_iso(self.data_cadastro)

    @staticmethod
    def _validar_data_iso(data_texto: str) -> None:
        try:
            datetime.strptime(data_texto.strip(), "%Y-%m-%d")
        except ValueError:
            raise ValueError(f"Data fora do padrão YYYY-MM-DD: '{data_texto}'.")