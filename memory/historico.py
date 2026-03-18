import tkinter as tk
from tkinter import scrolledtext, simpledialog, filedialog, messagebox
from utils import carregar_json
from fpdf import FPDF

def mostrar_historico():
    memoria = carregar_json("memoria.json")

    def filtrar_e_mostrar():
        palavra = entrada_filtro.get().lower()
        historico_box.delete("1.0", tk.END)
        for capitulo, conteudo in memoria.items():
            if palavra in capitulo.lower() or palavra in conteudo.lower():
                historico_box.insert(tk.END, f"{capitulo}:\n{conteudo}\n\n")
        historico_box.see(tk.END)

    def exportar_txt():
        caminho = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if caminho:
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(historico_box.get("1.0", tk.END))
            messagebox.showinfo("Exportação concluída", "Histórico exportado como .txt")

    def exportar_pdf():
        caminho = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
        if caminho:
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            linhas = historico_box.get("1.0", tk.END).splitlines()
            for linha in linhas:
                if linha.strip():
                    pdf.multi_cell(0, 10, linha)
            pdf.output(caminho)
            messagebox.showinfo("Exportação concluída", "Histórico exportado como .pdf")

    janela = tk.Toplevel()
    janela.title("Histórico de Aprendizado")
    janela.geometry("700x500")
    janela.configure(bg="#1e1e1e")

    entrada_filtro = tk.Entry(janela, bg="#252526", fg="white")
    entrada_filtro.pack(fill=tk.X, padx=10, pady=5)

    botao_filtro = tk.Button(janela, text="🔍 Filtrar", command=filtrar_e_mostrar, bg="#0e639c", fg="white")
    botao_filtro.pack(pady=5)

    historico_box = scrolledtext.ScrolledText(janela, wrap=tk.WORD, bg="#252526", fg="#d4d4d4")
    historico_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    botao_exportar_txt = tk.Button(janela, text="💾 Exportar .txt", command=exportar_txt, bg="#0e639c", fg="white")
    botao_exportar_txt.pack(side=tk.LEFT, padx=10, pady=5)

    botao_exportar_pdf = tk.Button(janela, text="📄 Exportar .pdf", command=exportar_pdf, bg="#0e639c", fg="white")
    botao_exportar_pdf.pack(side=tk.LEFT, padx=10, pady=5)

    filtrar_e_mostrar()
