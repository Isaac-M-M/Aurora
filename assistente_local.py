import tkinter as tk
from tkinter import scrolledtext, filedialog
from cerebro_llm import conversar_com_llm, processar_arquivo
from identidade import nome_ia, nome_mestre
from utils import salvar_historico
from utils import carregar_json
from historico import mostrar_historico
import os
from memoria import carregar_memoria as carregar_memoria, exportar_para_txt, exportar_para_pdf


# Interface
janela = tk.Tk()
janela.title(f"{nome_ia} - Assistente Pessoal")
janela.geometry("600x500")
janela.configure(bg="#1e1e1e")

# Caixa de saída
resposta_box = scrolledtext.ScrolledText(janela, wrap=tk.WORD, height=20, bg="#252526", fg="#d4d4d4")
resposta_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Campo de entrada
entrada_var = tk.StringVar()
entrada = tk.Entry(janela, textvariable=entrada_var, bg="#1e1e1e", fg="white")
entrada.pack(fill=tk.X, padx=10, pady=5)

def enviar():
    comando = entrada_var.get()
    if comando.strip():
        resposta_box.insert(tk.END, f"Você: {comando}\n")
        entrada_var.set("")
        resposta_box.insert(tk.END, f"{nome_ia}: Pensando...\n")
        janela.update()

        resposta = conversar_com_llm(comando)
        resposta_box.insert(tk.END, f"{nome_ia}: {resposta}\n\n")
        resposta_box.see(tk.END)

        # Salvar histórico da conversa
        salvar_historico(comando, resposta)

def enviar_arquivo():
    caminho = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf"), ("Text files", "*.txt")])
    if caminho:
        resposta_box.insert(tk.END, f"\nVocê enviou: {caminho}\n")
        resposta_box.insert(tk.END, f"{nome_ia}: Lendo e processando o conteúdo...\n")
        janela.update()
        resposta = processar_arquivo(caminho)
        resposta_box.insert(tk.END, f"{nome_ia}: {resposta}\n\n")
        resposta_box.see(tk.END)

# Botões
frame_botoes = tk.Frame(janela, bg="#1e1e1e")
frame_botoes.pack(pady=5)

botao_enviar = tk.Button(frame_botoes, text="Enviar", command=enviar, bg="#0e639c", fg="white")
botao_enviar.pack(side=tk.LEFT, padx=5)

botao_arquivo = tk.Button(frame_botoes, text="📎 Enviar Arquivo", command=enviar_arquivo, bg="#0e639c", fg="white")
botao_arquivo.pack(side=tk.LEFT, padx=5)

botao_historico = tk.Button(frame_botoes, text="📚 Ver Histórico", command=mostrar_historico, bg="#0e639c", fg="white")
botao_historico.pack(side=tk.LEFT, padx=5)





# Tecla Enter envia mensagem
janela.bind("<Return>", lambda event: enviar())

# Iniciar interface
resposta_box.insert(tk.END, f"{nome_ia}: Olá {nome_mestre}, estou pronta para conversar.\n\n")
janela.mainloop()

def exibir_historico():
    try:
        historico = carregar_json("historico_aprendizado.json")
        if not historico:
            resposta_box.insert(tk.END, f"{nome_ia}: Nenhum aprendizado registrado ainda.\n\n")
        else:
            resposta_box.insert(tk.END, f"{nome_ia}: Exibindo histórico de aprendizados:\n\n")
            for item in historico:
                cap = item.get("capitulo", "?")
                resp = item.get("resposta", "")
                resposta_box.insert(tk.END, f"📘 Capítulo {cap}:\n{resp}\n\n")
        resposta_box.see(tk.END)
    except Exception as e:
        resposta_box.insert(tk.END, f"{nome_ia}: Erro ao carregar o histórico: {e}\n\n")

# Função para exibir histórico na mesma janela
def mostrar_historico():
    resposta_box.insert(tk.END, f"\n\n--- {nome_ia}: Histórico de Aprendizado ---\n")
    historico = carregar_historico()
    if not historico:
        resposta_box.insert(tk.END, "Nenhum conteúdo aprendido ainda.\n\n")
        return

    for entrada in historico:
        capitulo = entrada.get("capitulo", "[Sem capítulo]")
        conteudo = entrada.get("conteudo", "[Sem conteúdo]")
        resposta_box.insert(tk.END, f"Capítulo: {capitulo}\n{conteudo}\n\n")
    resposta_box.insert(tk.END, "--- Fim do histórico ---\n\n")
    resposta_box.see(tk.END)

# Funções para exportação
def exportar_txt():
    caminho = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Arquivo TXT", "*.txt")])
    if caminho:
        exportar_historico_txt(caminho)
        resposta_box.insert(tk.END, f"{nome_ia}: Histórico exportado para {caminho}\n\n")


def exportar_pdf():
    caminho = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("Arquivo PDF", "*.pdf")])
    if caminho:
        exportar_historico_pdf(caminho)
        resposta_box.insert(tk.END, f"{nome_ia}: Histórico exportado para {caminho}\n\n")

# Adicionar botões na interface
def adicionar_botoes_historico():
    historico_frame = tk.Frame(janela, bg="#1e1e1e")
    historico_frame.pack(pady=5)

    btn_historico = tk.Button(historico_frame, text="📚 Ver Histórico", command=mostrar_historico, bg="#0e639c", fg="white")
    btn_historico.pack(side=tk.LEFT, padx=5)

    btn_exportar_txt = tk.Button(historico_frame, text="💾 Exportar TXT", command=exportar_txt, bg="#0e639c", fg="white")
    btn_exportar_txt.pack(side=tk.LEFT, padx=5)

    btn_exportar_pdf = tk.Button(historico_frame, text="📄 Exportar PDF", command=exportar_pdf, bg="#0e639c", fg="white")
    btn_exportar_pdf.pack(side=tk.LEFT, padx=5)

# Chamar essa função após os botões principais serem criados
adicionar_botoes_historico()