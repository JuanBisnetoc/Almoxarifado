from models.equipamento import Equipamento

'''
Esse módulo reune as principais 
funções por manipular os dados da tabela
no banco de dados.
'''

#Busca um equipamento pelo ID e retorna um objeto Equipamento.
def buscar_por_id(conn, equipamento_id):
    cur= conn.cursor()
    cur.execute("SELECT * FROM equipamentos WHERE id = ?", (equipamento_id,))
    row = cur.fetchone()
    return Equipamento.from_row(row) if row else None

#Lista todos os equipamentos ou apenas os de um determinado status
def listar(conn, status=None):
    cur= conn.cursor()
    if status:
        cur.execute("SELECT * FROM equipamentos WHERE status = ? ODER BY id", (status,))
    else:
        cur.execute("SELECT * FROM equipamentos ORDER BY id")
    return[Equipamento.from_row(row) for row in cur.fetchall()]

#Adiciona um novo equipamento ao banco e retorna o ID gerado.
def inserir(conn, numero_serie, marca, modelo, responsavel, status, data_cadastro):
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO equipamentos (numero_serie, marca, modelo, responsavel, status, data_cadastro) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        (numero_serie, marca, modelo, responsavel, status, data_cadastro),
    )
    return cur.lastrowid

#Atualiza um ou mais campos de um equipamento existente.
def atualizar_campos(conn, equipamento_id, **campos):
    """UPDATE direto e genérico. Não decide nada, só grava o que recebe."""
    if not campos:
        return
    colunas = ", ".join(f"{campo} = ?" for campo in campos)
    valores = list(campos.values()) + [equipamento_id]
    cur = conn.cursor()
    cur.execute(f"UPDATE equipamentos SET {colunas} WHERE id = ?", valores)


'''
PARA REMOVER EQUIPAMENTOS DO SISTEMA
Exclui um equipamento por ID
'''
def remover(conn, equipamento_id):
    cur = conn.cursor()
    cur.execute("DELETE FROM equipamentos WHERE id= ?", (equipamento_id,))
    return cur.rowcount >0

#Remove do histórico todos os registros relacionados ao equipamento.
def remover_por_equipamento(conn, equipamento_id):
    cur = conn.cursor()
    cur.execute("DELETE FROM historico_equipamentos WHERE equipamento_id = ?", (equipamento_id,))

#Verifica se já existe um equipamento com o mesmo número de série, evitando repetição
def existe_numero_serie(conn, numero_serie, ignorar_id=None):
    cur = conn.cursor()
    if ignorar_id:
        cur.execute(
            "SELECT id FROM equipamentos WHERE numero_serie = ? AND id != ?",
            (numero_serie, ignorar_id),
        )
    else:
        cur.execute("SELECT id FROM equipamentos WHERE numero_serie = ?", (numero_serie,))
    return cur.fetchone() is not None
