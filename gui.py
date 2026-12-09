import os
from tkinter import *
from tkinter import ttk

janela = Tk()

janela.title("Clientes – Gestão de estabelecimentos")
janela.geometry("900x500")
janela.minsize(600, 300)
janela.iconbitmap(os.path.join(os.path.dirname(__file__), "favicon.ico"))

colunas = ("nome", "morada", "localidade", "zona")
cabecalhos = ("Nome", "Morada", "Localidade", "Zona")
larguras = (250, 300, 200, 120)

tabela = ttk.Treeview(janela, columns=colunas, show="headings")
scrollbar = ttk.Scrollbar(janela, orient=VERTICAL)

for coluna, cabecalho, largura in zip(colunas, cabecalhos, larguras):
    tabela.heading(coluna, text=cabecalho)
    tabela.column(coluna, width=largura, anchor="w")

tabela.grid(column=0, row=0, sticky="nsew")
scrollbar.grid(column=1, row=0, sticky="ns")

scrollbar.config(command=tabela.yview)
tabela.config(yscrollcommand=scrollbar.set)

janela.grid_rowconfigure(index=0, weight=1)
janela.grid_columnconfigure(index=0, weight=1)

janela.mainloop()