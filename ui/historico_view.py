'''
Esse módulo define a tela de histórico da aplicação.
responsável por exibir todas as alterações realizadas nos equipamentos.
'''

import tkinter as tk
from tkinter import ttk
import customtkinter as ctk

import config
from services import equipamento_service as equip_service


class HistoricoView(ctk.CTkFrame):
    #nicializa a tela, recebe opcionalmente o ID de um equipamento e carrega o histórico correspondente.
    def __init__(self, parent, equipamento_id=None):
        super().__init__(parent, fg_color=config.CUSTOM_FRAME)
        self.equipamento_id = equipamento_id
        self._build_ui()
        self._carregar_historico()

    '''#Monta a interface gráfica, criando o título e a tabela(TreeView)
    Onde o histórico será exibido. As colunas mudam conforme o tipo de histórico:
    Histórico de um equipamento: Campo, valor anterior, valor novo e data
    Histórico geral: Equipamento, campo, valor anterior, valor novo e data.
    '''

    def _build_ui(self):
        titulo = "Histórico do equipamento" if self.equipamento_id else "Histórico geral"
        ctk.CTkLabel(
            self, text=titulo, text_color=config.CUSTOM_TEXT,
            font=ctk.CTkFont(size=18, weight="bold"),
        ).pack(pady=(16, 12), padx=16, anchor=tk.W)

        tree_frame = ctk.CTkFrame(self, fg_color=config.CUSTOM_INPUT_BG)
        tree_frame.pack(fill="both", expand=True, padx=16, pady=(0, 16))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", background="#1f1f1f", fieldbackground="#1f1f1f",
            foreground="white", rowheight=28, borderwidth=0,
        )
        style.configure("Treeview.Heading", background="#2b2b2b", foreground="white", relief="flat")

        if self.equipamento_id:
            colunas = ["Status", "De", "Para", "Data"]
        else:
            colunas = ["Equipamento", "Status", "De", "Para", "Data"]

        self.tree = ttk.Treeview(tree_frame, columns=colunas, show="headings", selectmode="browse")
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=160, anchor=tk.W)
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(fill="both", expand=True)

    #Busca os registros por meio da camada de serviçpos e preenche a tabela com as informações.
    def _carregar_historico(self):
        self.tree.delete(*self.tree.get_children())
        if self.equipamento_id:
            registros = equip_service.historico_do_equipamento(self.equipamento_id)
            for h in registros:
                self.tree.insert(
                    "", tk.END,
                    values=(h["campo"], h["valor_anterior"] or "-", h["valor_novo"] or "-", h["data_alteracao"]),
                )
        else:
            registros = equip_service.historico_geral()
            for h in registros:
                self.tree.insert(
                    "", tk.END,
                    values=(
                        h["equipamento_nome"] or "-", h["campo"],
                        h["valor_anterior"] or "-", h["valor_novo"] or "-", h["data_alteracao"],
                    ),
                )