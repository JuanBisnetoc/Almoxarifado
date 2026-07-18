import os
import sys
import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.connection import inicializar_banco, conexao
from repositories import equipamento_repository as equip_repo
import config


"""def popular_dados_iniciais():
    with conexao() as conn:
        if equip_repo.listar(conn):
            return
        data_cadastro = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        exemplos = [
            ("SN001", "Dell", "Latitude 5420", "João Silva", config.STATUS_FUNCIONANDO),
            ("SN002", "Lenovo", "ThinkPad T14", "Maria Souza", config.STATUS_FUNCIONANDO),
            ("SN003", "HP", "EliteBook 840", None, config.STATUS_MANUTENCAO),
        ]
        for numero_serie, marca, modelo, responsavel, status in exemplos:
            equip_repo.inserir(conn, numero_serie, marca, modelo, responsavel, status, data_cadastro)
"""

def main():
    inicializar_banco()
   # popular_dados_iniciais()

    from ui.app import PIMApp
    app = PIMApp()
    app.mainloop()


if __name__ == "__main__":
    main()