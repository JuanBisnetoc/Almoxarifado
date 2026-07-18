import datetime

import config
from database.connection import conexao
from repositories import equipamento_repository as equip_repo
from repositories import historico_repository as hist_repo


class EquipamentoInvalido(Exception):
    pass


class NumeroSerieDuplicado(Exception):
    pass


def cadastrar(numero_serie, marca, modelo, responsavel=None, status=config.STATUS_FUNCIONANDO):
    numero_serie = (numero_serie or "").strip()
    marca = (marca or "").strip()
    modelo = (modelo or "").strip()
    responsavel = (responsavel or "").strip() or None

    if not numero_serie or not marca or not modelo:
        raise EquipamentoInvalido("Número de série, marca e modelo são obrigatórios.")

    data_cadastro = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with conexao() as conn:
        if equip_repo.existe_numero_serie(conn, numero_serie):
            raise NumeroSerieDuplicado(
                f"Já existe um equipamento com o número de série '{numero_serie}'."
            )

        equipamento_id = equip_repo.inserir(
            conn, numero_serie, marca, modelo, responsavel, status, data_cadastro
        )
        hist_repo.registrar_alteracao_equipamento(
            conn, equipamento_id, "status", None, status
        )
        return equipamento_id


def atualizar(equipamento_id, numero_serie=None, marca=None, modelo=None, responsavel=None, status=None):
    """
    Compara campo a campo com o valor atual e só grava (e registra histórico)
    o que realmente mudou.
    """
    with conexao() as conn:
        atual = equip_repo.buscar_por_id(conn, equipamento_id)
        if not atual:
            raise EquipamentoInvalido("Equipamento não encontrado.")

        campos_novos = {}

        if numero_serie is not None:
            numero_serie = numero_serie.strip()
            if numero_serie and numero_serie != atual.numero_serie:
                if equip_repo.existe_numero_serie(conn, numero_serie, ignorar_id=equipamento_id):
                    raise NumeroSerieDuplicado(
                        f"Já existe um equipamento com o número de série '{numero_serie}'."
                    )
                campos_novos["numero_serie"] = numero_serie
                hist_repo.registrar_alteracao_equipamento(
                    conn, equipamento_id, "numero_serie", atual.numero_serie, numero_serie
                )

        if marca is not None:
            marca = marca.strip()
            if marca and marca != atual.marca:
                campos_novos["marca"] = marca
                hist_repo.registrar_alteracao_equipamento(
                    conn, equipamento_id, "marca", atual.marca, marca
                )

        if modelo is not None:
            modelo = modelo.strip()
            if modelo and modelo != atual.modelo:
                campos_novos["modelo"] = modelo
                hist_repo.registrar_alteracao_equipamento(
                    conn, equipamento_id, "modelo", atual.modelo, modelo
                )

        if responsavel is not None:
            responsavel = responsavel.strip() or None
            if responsavel != atual.responsavel:
                campos_novos["responsavel"] = responsavel
                hist_repo.registrar_alteracao_equipamento(
                    conn,
                    equipamento_id,
                    "responsavel",
                    atual.responsavel or "Sem responsável",
                    responsavel or "Sem responsável",
                )

        if status is not None and status != atual.status:
            campos_novos["status"] = status
            hist_repo.registrar_alteracao_equipamento(
                conn, equipamento_id, "status", atual.status, status
            )

        if campos_novos:
            equip_repo.atualizar_campos(conn, equipamento_id, **campos_novos)

        return True


def _transicionar_status(equipamento_id, novo_status):
    with conexao() as conn:
        atual = equip_repo.buscar_por_id(conn, equipamento_id)
        if not atual:
            raise EquipamentoInvalido("Equipamento não encontrado.")
        if atual.status == novo_status:
            return False
        equip_repo.atualizar_campos(conn, equipamento_id, status=novo_status)
        hist_repo.registrar_alteracao_equipamento(
            conn, equipamento_id, "status", atual.status, novo_status
        )
        return True


def enviar_para_manutencao(equipamento_id):
    return _transicionar_status(equipamento_id, config.STATUS_MANUTENCAO)


def marcar_como_funcionando(equipamento_id):
    return _transicionar_status(equipamento_id, config.STATUS_FUNCIONANDO)


def enviar_para_teste(equipamento_id):
    return _transicionar_status(equipamento_id, config.STATUS_TESTE)


def remover(equipamento_id):
    with conexao() as conn:
        atual = equip_repo.buscar_por_id(conn, equipamento_id)
        if not atual:
            raise EquipamentoInvalido("Equipamento não encontrado.")
        hist_repo.remover_por_equipamento(conn, equipamento_id)
        equip_repo.remover(conn, equipamento_id)
        return True


def listar(status=None):
    with conexao() as conn:
        return equip_repo.listar(conn, status=status)


def buscar_por_id(equipamento_id):
    with conexao() as conn:
        return equip_repo.buscar_por_id(conn, equipamento_id)


def historico_do_equipamento(equipamento_id):
    with conexao() as conn:
        return hist_repo.listar_por_equipamento(conn, equipamento_id)


def historico_geral():
    with conexao() as conn:
        return hist_repo.listar_combinado(conn)