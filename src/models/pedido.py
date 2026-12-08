from dataclasses import dataclass
from datetime import datetime
from typing import Optional

STATUS_PERMITIDOS = {"APROVADO", "PENDENTE", "CANCELADO"}


@dataclass
class Pedido:
    pedido_id: str
    cliente_id: Optional[int]
    valor: float
    status: str
    data_pedido: str

    def __post_init__(self) -> None:
        self.pedido_id = str(self.pedido_id).strip()
        if not self.pedido_id:
            raise ValueError("pedido_id não pode ser vazio.")

        if self.cliente_id is None or int(self.cliente_id) <= 0:
            raise ValueError("Pedido órfão: cliente_id inválido ou nulo.")
        self.cliente_id = int(self.cliente_id)

        self.valor = float(self.valor)
        if self.valor <= 0:
            raise ValueError(f"Valor do pedido deve ser maior que zero: {self.valor}.")

        self.status = str(self.status).strip().upper()
        if self.status not in STATUS_PERMITIDOS:
            raise ValueError(f"Status inválido: '{self.status}'.")

        self._validar_data_iso(self.data_pedido)

    @staticmethod
    def _validar_data_iso(data_texto: str) -> None:
        try:
            datetime.strptime(str(data_texto).strip(), "%Y-%m-%d")
        except ValueError:
            raise ValueError(f"Data fora do padrão YYYY-MM-DD: '{data_texto}'.")