import requests
from identidade import nome_ia, nome_mestre
from leitor_arquivos import ler_arquivo
from utils import salvar_json  # se já estiver usando memória
import fitz  # PyMuPDF
import os
from utils import salvar_json

def processar_arquivo(caminho):
    try:
        conteudo = ler_arquivo(caminho)
        if not conteudo:
            return "O arquivo está vazio ou não pôde ser lido."
        resposta = conversar_com_llm(f"Aprenda o conteúdo do arquivo enviado:\n\n{conteudo}")
        return f"Aprendizado concluído com sucesso. {resposta}"
    except Exception as e:
        return f"Ocorreu um erro ao processar o arquivo: {str(e)}"

def conversar_com_llm(pergunta: str, modelo: str = "phi3") -> str:
    try:
        resposta = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": modelo,
                "prompt": f"{nome_ia}: {pergunta}",
                "stream": False
            },
            timeout=240  # tempo suficiente para gerar resposta
        )

        data = resposta.json()

        if isinstance(data, dict) and "response" in data:
            return data["response"].strip()

        return "⚠️ Resposta vazia."

    except requests.exceptions.ReadTimeout:
        return f"❌ Erro: tempo de resposta excedido para o modelo {modelo}."
    except Exception as e:
        return f"❌ Erro ao consultar o modelo {modelo}: {str(e)}"

def dividir_em_capitulos(texto, tamanho_maximo=1000):
    palavras = texto.split()
    capitulos = []
    cap = []
    contador = 0

    for palavra in palavras:
        cap.append(palavra)
        contador += len(palavra) + 1
        if contador >= tamanho_maximo:
            capitulos.append(" ".join(cap))
            cap = []
            contador = 0

    if cap:
        capitulos.append(" ".join(cap))

    return capitulos

def extrair_texto_de_arquivo(caminho):
    if caminho.endswith(".pdf"):
        doc = fitz.open(caminho)
        texto = ""
        for pagina in doc:
            texto += pagina.get_text()
        doc.close()
        return texto
    elif caminho.endswith(".txt"):
        with open(caminho, "r", encoding="utf-8") as f:
            return f.read()
    return ""

def processar_arquivo(caminho, nome_ia="Aurora"):
    texto = extrair_texto_de_arquivo(caminho)
    if not texto:
        return "Não consegui ler o conteúdo do arquivo."

    capitulos = dividir_em_capitulos(texto, tamanho_maximo=1500)
    aprendizados = []
    for i, capitulo in enumerate(capitulos):
        prompt = f"{nome_ia}, aprenda o conteúdo abaixo e guarde como conhecimento para o futuro:\n\n{capitulo}"
        resposta = conversar_com_llm(prompt)
        aprendizados.append({"capitulo": i + 1, "resposta": resposta})

    salvar_json("historico_aprendizado.json", aprendizados)
    return f"Aprendizado concluído: {len(capitulos)} partes processadas."