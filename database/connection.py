'''
Essa parte do código é responsável por criar e gerenciar  a conexão com o banco de dados usando SQLite3
*import os -Trabalha com os caminhos de arquivos e pastas
*import sqlite3 -permite conectar e manipular o banco SQlite
*contextmanager -Faz com que a conexão seja aberta e fechada automaticamente usando with
'''
import os
import sqlite3 
from contextlib import contextmanager
_DIR_BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(_DIR_BASE, "pim.db")
SCHEMA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "schema.sql")


'''
Função que lê o arquivo schema.sql
conecta ao banco
executa os comandos sql para criar tabelas (Se elas não existirem)
Salva as alterações no banco (commit)
fecha a conexão
'''

def inicializar_banco(db_path=DB_FILE):
    """Cria as tabelas caso ainda não existam."""
    with open(SCHEMA_FILE, "r", encoding="utf-8") as arquivo:
        schema = arquivo.read()
    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(schema)
        conn.commit()
    finally:
        conn.close()

'''
Função que abre a conexão
ativa FK (Chaves estrangeiras)
Salva automaticamente (commit) se tudo der certo
desfaz alterações (Rollback) se der algum erro
fecha a conexão no final.
'''

@contextmanager
def conexao(db_path=DB_FILE):
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()
