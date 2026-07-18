import tkinter as tk

try:
    import customtkinter as ctk
except ImportError:
    raise ImportError(
        "O módulo customtkinter não está instalado. Instale com: python -m pip install customtkinter"
    )

import config
from ui.equipamentos_view import EquipamentosView
from ui.historico_view import HistoricoView

class PIMApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(config.APP_TITLE)
        self.geometry("1150x750")
        self.minsize(100, 650)
        self.configure(fg_color=config.CUSTOM_BG)
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("dark-blue")


        self._build_header()
        self._build_sidebar()
        
        self.content_frame = ctk.CTkFrame(self, fg_color=config.CUSTOM_FRAME)
        self.content_frame.place(relx=0.16, rely=0.08, relwidth=0.84, relheight=0.92)

        self.mostrar_equipamentos()

    def _build_header(self):
        header = ctk.CTkFrame(self, fg_color=config.CUSTOM_FRAME)
        header.place(relx=0, rely=0, relwidth=1, relheight=0.08)
        ctk.CTkLabel(
            header, text="Controle de Equipamentos", font=ctk.CTkFont(size=22, weight="bold"),
            text_color=config.CUSTOM_TEXT,
        ).place(relx=0.02, rely=0.30)

    def _build_sidebar(self):
        sidebar = ctk.CTkFrame(self, fg_color="#1f1f1f")
        sidebar.place(relx=0, rely=0.08, relwidth=0.16, relheight=0.92)

        ctk.CTkLabel(
            sidebar, text="Menu", text_color=config.CUSTOM_TEXT,
            font=ctk.CTkFont(size=14, weight="bold"),
        ).pack(pady=(16, 12), padx=8)

        ctk.CTkButton(
            sidebar, text="Equipamentos", width=140, fg_color=config.CUSTOM_ACCENT,
            hover_color="#d32f2f", command=self.mostrar_equipamentos,
        ).pack(pady=8, padx=8)

        ctk.CTkButton(
            sidebar, text="Histórico", width=140, fg_color=config.CUSTOM_ACCENT,
            hover_color="#d32f2f", command=self.mostrar_historico,
        ).pack(pady=8, padx=8)

    def _limpar_conteudo(self):
        for child in self.content_frame.winfo_children():
            child.destroy()

    def mostrar_equipamentos(self):
        self._limpar_conteudo()
        EquipamentosView(self.content_frame).pack(fill="both", expand=True)

    def mostrar_historico(self, equipamento_id=None):
        self._limpar_conteudo()
        HistoricoView(self.content_frame, equipamento_id=equipamento_id).pack(fill="both", expand=True)