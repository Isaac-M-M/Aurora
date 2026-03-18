import json
import os

CAMINHO_MEMORIA = "memoria_aurora.json"

# Carrega a memória de longo prazo
def carregar_memoria():
    if os.path.exists(CAMINHO_MEMORIA):
        with open(CAMINHO_MEMORIA, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# Salva um novo aprendizado
def salvar_aprendizado(titulo, capitulo, texto):
    memoria = carregar_memoria()
    memoria.append({
        "titulo": titulo,
        "capitulo": capitulo,
        "conteudo": texto
    })
    with open(CAMINHO_MEMORIA, "w", encoding="utf-8") as f:
        json.dump(memoria, f, indent=4, ensure_ascii=False)

# Filtra por capítulo
def filtrar_por_capitulo(capitulo):
    memoria = carregar_memoria()
    return [item for item in memoria if item["capitulo"] == capitulo]

# Filtra por palavra-chave
def filtrar_por_palavra_chave(palavra):
    memoria = carregar_memoria()
    return [item for item in memoria if palavra.lower() in item["conteudo"].lower()]

# Exporta histórico para TXT
def exportar_para_txt(nome_arquivo="historico.txt"):
    memoria = carregar_memoria()
    with open(nome_arquivo, "w", encoding="utf-8") as f:
        for item in memoria:
            f.write(f"Título: {item['titulo']}\n")
            f.write(f"Capítulo: {item['capitulo']}\n")
            f.write(f"Conteúdo:\n{item['conteudo']}\n")
            f.write("=" * 50 + "\n")

# Exporta histórico para PDF
def exportar_para_pdf(nome_arquivo="historico.pdf"):
    from fpdf import FPDF

    memoria = carregar_memoria()
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    for item in memoria:
        pdf.cell(200, 10, txt=f"Título: {item['titulo']}", ln=True)
        pdf.cell(200, 10, txt=f"Capítulo: {item['capitulo']}", ln=True)
        pdf.multi_cell(0, 10, txt=f"Conteúdo:\n{item['conteudo']}")
        pdf.cell(200, 10, txt="=" * 50, ln=True)

    pdf.output(nome_arquivo)
