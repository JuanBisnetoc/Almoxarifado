'''
Esse módulo define a tela de gerenciamento de equipamentos da aplicaçãom
utilizando o CustomTkinter e TkInter
'''

import tkinter as tk
import tkinter.messagebox as msg
from tkinter import ttk
import customtkinter as ctk

import config
from services import equipamento_service as equip_service


class EquipamentosView(ctk.CTkFrame):
    #Inicializa a tela, cria a interface e carrega os equipamentos cadastrados.
    def __init__(self, parent):
        super().__init__(parent, fg_color=config.CUSTOM_FRAME)
        self._equipamento_selecionado_id = None
        self._build_ui()
        self._carregar_equipamentos()

    '''
    Monta toda a interface, incluindo:
    Tabela de equipamentos (TreeView)
    Botões de ações (Remover, manutenção, funcionando e teste)
    Formulário para cadastrar novos equipamentos.
    Formulario para editar o equipamento selecionado
    '''
    def _build_ui(self):
        ctk.CTkLabel(
            self, text="Equipamentos", text_color=config.CUSTOM_TEXT,
            font=ctk.CTkFont(size=18, weight="bold"),
        ).pack(pady=(16, 12), padx=16, anchor=tk.W)

        tree_frame = ctk.CTkFrame(self, fg_color=config.CUSTOM_INPUT_BG)
        tree_frame.place(relx=0.02, rely=0.10, relwidth=0.64, relheight=0.80)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", background="#1f1f1f", fieldbackground="#1f1f1f",
            foreground="white", rowheight=28, borderwidth=0,
        )
        style.configure("Treeview.Heading", background="#2b2b2b", foreground="white", relief="flat")
        style.map("Treeview", background=[("selected", config.CUSTOM_ACCENT)])

        colunas = ["ID", "Série", "Marca", "Modelo", "Responsável", "Status"]
        larguras = [50, 110, 110, 110, 130, 110]
        self.tree = ttk.Treeview(tree_frame, columns=colunas, show="headings", selectmode="browse")
        for col, largura in zip(colunas, larguras):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=largura, anchor=tk.W)
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self._ao_selecionar)

        acoes_frame = ctk.CTkFrame(self, fg_color="#1a1a1a")
        acoes_frame.place(relx=0.02, rely=0.91, relwidth=0.64, relheight=0.07)
        ctk.CTkButton(
            acoes_frame, text="Remover Equipamento", fg_color="#424242",
            hover_color="#212121", command=self._remover_equipamento,
        ).pack(side=tk.LEFT, padx=4, pady=6)

        ctk.CTkButton(
            acoes_frame, text="Enviar p/ manutenção", fg_color="#c62828",
            hover_color="#b71c1c", command=self._enviar_manutencao,
        ).pack(side=tk.LEFT, padx=4, pady=6)
        ctk.CTkButton(
            acoes_frame, text="Marcar como funcionando", fg_color="#2e7d32",
            hover_color="#256428", command=self._marcar_funcionando,
        ).pack(side=tk.LEFT, padx=4, pady=6)
        ctk.CTkButton(
            acoes_frame, text="Enviar p/ teste", fg_color="#f9a825",
            hover_color="#c17900", command=self._enviar_teste,
        ).pack(side=tk.LEFT, padx=4, pady=6)

        painel = ctk.CTkScrollableFrame(self, fg_color="#242424")
        painel.place(relx=0.68, rely=0.10, relwidth=0.30, relheight=0.80)

        ctk.CTkLabel(
            painel, text="Cadastrar equipamento", text_color=config.CUSTOM_TEXT,
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(pady=(12, 6))
        self.novo_serie = ctk.CTkEntry(painel, placeholder_text="Número de série", width=260)
        self.novo_marca = ctk.CTkEntry(painel, placeholder_text="Marca", width=260)
        self.novo_modelo = ctk.CTkEntry(painel, placeholder_text="Modelo", width=260)
        self.novo_responsavel = ctk.CTkEntry(painel, placeholder_text="Responsável (opcional)", width=260)
        self.novo_status = ctk.CTkOptionMenu(painel, values=config.STATUS_OPCOES, width=260)
        self.novo_status.set(config.STATUS_FUNCIONANDO)
        for campo in (self.novo_serie, self.novo_marca, self.novo_modelo, self.novo_responsavel, self.novo_status):
            campo.pack(pady=6)
        ctk.CTkButton(
            painel, text="Adicionar", width=260, fg_color=config.CUSTOM_ACCENT,
            hover_color="#d32f2f", command=self._adicionar,
        ).pack(pady=(8, 20))

        ctk.CTkLabel(
            painel, text="Editar selecionado", text_color=config.CUSTOM_TEXT,
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(pady=(6, 6))
        self.edit_serie = ctk.CTkEntry(painel, placeholder_text="Número de série", width=260)
        self.edit_marca = ctk.CTkEntry(painel, placeholder_text="Marca", width=260)
        self.edit_modelo = ctk.CTkEntry(painel, placeholder_text="Modelo", width=260)
        self.edit_responsavel = ctk.CTkEntry(painel, placeholder_text="Responsável", width=260)
        for campo in (self.edit_serie, self.edit_marca, self.edit_modelo, self.edit_responsavel):
            campo.pack(pady=6)
        ctk.CTkButton(
            painel, text="Salvar edição", width=260, fg_color="#333",
            hover_color="#444", command=self._salvar_edicao,
        ).pack(pady=(8, 6))


    #Busca os equipamentos no banco e exibe na tela.
    def _carregar_equipamentos(self):
        self.tree.delete(*self.tree.get_children())
        for eq in equip_service.listar():
            self.tree.insert(
                "", tk.END,
                values=(eq.id, eq.numero_serie, eq.marca, eq.modelo, eq.responsavel or "-", eq.status),
            )
    #PReenche os campos de edição com os dados de equipamento selecionado.
    def _ao_selecionar(self, event=None):
        selecionado = self.tree.selection()
        if not selecionado:
            self._equipamento_selecionado_id = None
            return
        valores = self.tree.item(selecionado[0])["values"]
        self._equipamento_selecionado_id = valores[0]

        self.edit_serie.delete(0, tk.END)
        self.edit_serie.insert(0, valores[1])
        self.edit_marca.delete(0, tk.END)
        self.edit_marca.insert(0, valores[2])
        self.edit_modelo.delete(0, tk.END)
        self.edit_modelo.insert(0, valores[3])
        self.edit_responsavel.delete(0, tk.END)
        if valores[4] != "-":
            self.edit_responsavel.insert(0, valores[4])
    #Adiciona um equipamento novo e atualiza a lista.
    def _adicionar(self):
        try:
            equip_service.cadastrar(
                numero_serie=self.novo_serie.get(),
                marca=self.novo_marca.get(),
                modelo=self.novo_modelo.get(),
                responsavel=self.novo_responsavel.get(),
                status=self.novo_status.get(),
            )
        except equip_service.EquipamentoInvalido as erro:
            msg.showwarning("Equipamento", str(erro))
            return
        except equip_service.NumeroSerieDuplicado as erro:
            msg.showerror("Equipamento", str(erro))
            return

        for campo in (self.novo_serie, self.novo_marca, self.novo_modelo, self.novo_responsavel):
            campo.delete(0, tk.END)
        self.novo_status.set(config.STATUS_FUNCIONANDO)
        self._carregar_equipamentos()
        msg.showinfo("Equipamento", "Equipamento cadastrado com sucesso.")
    
    #Salva as alterações feitas em um equipamento.
    def _salvar_edicao(self):
        if not self._equipamento_selecionado_id:
            msg.showwarning("Equipamento", "Selecione um equipamento para editar.")
            return
        try:
            equip_service.atualizar(
                self._equipamento_selecionado_id,
                numero_serie=self.edit_serie.get(),
                marca=self.edit_marca.get(),
                modelo=self.edit_modelo.get(),
                responsavel=self.edit_responsavel.get(),
            )
        except equip_service.NumeroSerieDuplicado as erro:
            msg.showerror("Equipamento", str(erro))
            return
        except equip_service.EquipamentoInvalido as erro:
            msg.showwarning("Equipamento", str(erro))
            return
        self._carregar_equipamentos()
        msg.showinfo("Equipamento", "Equipamento atualizado com sucesso.")

    #Verifica se tem um equipamento selecionado antes de executar alguma ação
    def _exigir_selecao(self):
        if not self._equipamento_selecionado_id:
            msg.showwarning("Equipamento", "Selecione um equipamento na lista.")
            return False
        return True
    #Altera o status para manutenção
    def _enviar_manutencao(self):
        if not self._exigir_selecao():
            return
        equip_service.enviar_para_manutencao(self._equipamento_selecionado_id)
        self._carregar_equipamentos()

    #Altera o status para Funcionando
    def _marcar_funcionando(self):
        if not self._exigir_selecao():
            return
        equip_service.marcar_como_funcionando(self._equipamento_selecionado_id)
        self._carregar_equipamentos()
    
    #Altera o status para teste
    def _enviar_teste(self):
        if not self._exigir_selecao():
            return
        equip_service.enviar_para_teste(self._equipamento_selecionado_id)
        self._carregar_equipamentos()

    #Solicita confirmação e remove o equipamento do sistema.
    def _remover_equipamento(self):
        if not self._exigir_selecao():
            return
        confirmar = msg .askyesno(
            "Remover Equipamento",
            "Tem certeza que deseja remover esse equipamento?" 
        )
        if not confirmar:
            return
        equip_service.remover(self._equipamento_selecionado_id)
        self._equipamento_selecionado_id = None
        self._carregar_equipamentos()
        msg.showinfo("Equipamento", "Equipamento removido com sucesso.")