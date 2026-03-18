import os

def ler_arquivo(caminho):
    extensao = os.path.splitext(caminho)[1].lower()

    if extensao == ".txt":
        return ler_txt(caminho)
    elif extensao == ".pdf":
        return ler_pdf(caminho)
    else:
        return "❌ Formato de arquivo não suportado. Envie arquivos .txt ou .pdf."

def ler_txt(caminho):
    try:
        with open(caminho, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"❌ Erro ao ler arquivo TXT: {e}"

def ler_pdf(caminho):
    try:
        import fitz  # PyMuPDF
    except ImportError:
        return "❌ Biblioteca 'PyMuPDF' (fitz) não encontrada. Instale com: pip install PyMuPDF"

    try:
        texto = ""
        with fitz.open(caminho) as doc:
            for pagina in doc:
                texto += pagina.get_text()
        return texto
    except Exception as e:
        return f"❌ Erro ao ler arquivo PDF: {e}"
