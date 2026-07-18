from dataclasses import dataclass
from typing import Optional

'''
Esse código define a classe 'Equipamento', que representa um equipamento do sistema.
@dataclass cria automaticamente o construtor (__init__) e outros métodos, deixando o código menor
Optional- Indica que um atributo pode ser none

A classe possui os seguintes atributos:
id
numero_serie
marca
modelo
responsavel
status
data_cadastro
O método from_row() recebe uma linha retornada pelo banco de dados(sqlite3.row)
e a transforma em um objeto Equipamento.
'''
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