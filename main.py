'''
Esse é o modulo principal da aplicaçãom responsável por iniciar o sistema.

Importações:

Carregam os módulos necessários, como banco de dados, configurações e interface gŕafica.
'''

import os
import sys
import datetime

#Adiciona a pasta principal do projeto ao caminho de busca do Python, permitindo importar os módulos corretamente.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database.connection import inicializar_banco, conexao
from repositories import equipamento_repository as equip_repo
import config

#Função criada para inserir equipamentos de exemplo no banco durante os testes.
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

#Inicializa o banco de dados, cria a janela principal da aplicação (PIMApp) e inicia a interface gŕafica com mainloop()
def main():
    inicializar_banco()
   # popular_dados_iniciais()

    from ui.app import PIMApp
    app = PIMApp()
    app.mainloop()

#Garante que a função main() seja executada apeans quando esse arquivo for iniciado diretamente.
if __name__ == "__main__":
    main()