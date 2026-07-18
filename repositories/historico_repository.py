import datetime

'''Registra no histórico qualquer alteração feita em um equipamento
armazenando o campo alterado, o valor antigo, o novo valor,
e a data da alteração'''
def registrar_alteracao_equipamento(conn, equipamento_id, campo, valor_anterior, valor_novo):
    cur = conn.cursor()
    data_alteracao = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cur.execute(
        "INSERT INTO historico_equipamentos (equipamento_id, campo, valor_anterior, valor_novo, data_alteracao) "
        "VALUES (?, ?, ?, ?, ?)",
        (equipamento_id, campo, valor_anterior, valor_novo, data_alteracao),
    )

'''
Exibe o histórico de alterações de um equipamento específico,
ordenado de mais recente para a mais antiga
'''
def listar_por_equipamento(conn, equipamento_id):
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM historico_equipamentos WHERE equipamento_id = ? ORDER BY data_alteracao DESC",
        (equipamento_id,),
    )
    return [dict(row) for row in cur.fetchall()]

'''
Lista o histórico de todos os equipamentos,
mostrando também o número
de série, a marca e o modelo de cada equipamento.
'''
def listar_combinado(conn):
    """Histórico de todos os equipamentos, já com o nome do equipamento resolvido."""
    cur = conn.cursor()
    cur.execute(
        "SELECT h.id, h.campo, h.valor_anterior, h.valor_novo, h.data_alteracao, "
        "e.numero_serie || ' - ' || e.marca || ' ' || e.modelo AS equipamento_nome "
        "FROM historico_equipamentos h "
        "LEFT JOIN equipamentos e ON h.equipamento_id = e.id "
        "ORDER BY h.data_alteracao DESC"
    )
    return [dict(row) for row in cur.fetchall()]

#remover equipamento

def remover_por_equipamento(conn, equipamento_id):
    cur = conn.cursor()
    cur.execute("DELETE FROM historico_equipamentos WHERE equipamento_id = ?", (equipamento_id,))