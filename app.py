# app.py (atualizado)
import tkinter as tk
from tkinter import filedialog, scrolledtext
from assistente_local import processar_mensagem
from leitor_arquivos import processar_arquivo

def enviar():
    entrada = campo_entrada.get()
    campo_entrada.delete(0, tk.END)
    chat.insert(tk.END, f"Você: {entrada}\n")
    resposta = processar_mensagem(entrada)
    chat.insert(tk.END, f"Aurora: {resposta}\n")

def enviar_arquivo():
    caminho = filedialog.askopenfilename(filetypes=[("Arquivos de texto e PDF", "*.txt *.pdf")])
    if caminho:
        resposta = processar_arquivo(caminho)
        chat.insert(tk.END, f"Aurora: {resposta}\n")

janela = tk.Tk()
janela.title("Aurora - Assistente Pessoal")

chat = scrolledtext.ScrolledText(janela, wrap=tk.WORD, width=60, height=20)
chat.pack(padx=10, pady=10)

campo_entrada = tk.Entry(janela, width=50)
campo_entrada.pack(side=tk.LEFT, padx=(10, 0), pady=(0, 10))

botao_enviar = tk.Button(janela, text="Enviar", command=enviar)
botao_enviar.pack(side=tk.LEFT, padx=(5, 0), pady=(0, 10))

botao_arquivo = tk.Button(janela, text="Enviar Arquivo", command=enviar_arquivo)
botao_arquivo.pack(side=tk.LEFT, padx=(5, 10), pady=(0, 10))

janela.mainloop()
