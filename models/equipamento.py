from dataclasses import dataclass
from typing import Optional


@dataclass
class Equipamento:
    id: Optional[int]
    numero_serie: str
    marca: str
    modelo: str
    responsavel: Optional[str]
    status: str
    data_cadastro: str

    @staticmethod
    def from_row(row):
        return Equipamento(
            id=row["id"],
            numero_serie=row["numero_serie"],
            marca=row["marca"],
            modelo=row["modelo"],
            responsavel=row["responsavel"],
            status=row["status"],
            data_cadastro=row["data_cadastro"],
        )