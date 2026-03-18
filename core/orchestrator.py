# orchestrator.py

from leitor_arquivos import ler_arquivo
from acoes_pc import executar_comando
from cerebro_llm import conversar_com_llm


def decidir_acao(comando: str):
    comando = comando.lower()

    if "arquivo" in comando or "ler" in comando:
        return "arquivo"
    elif "abrir" in comando or "executar" in comando:
        return "sistema"
    elif "vaga" in comando or "emprego" in comando:
        return "vagas"
    else:
        return "ia"


def executar_acao(acao, comando, memoria, pendentes):
    
    # 🧠 Memória primeiro (rápido)
    if comando in memoria:
        return memoria[comando]

    # ⚡ Cache (evita repetir IA)
    if comando in pendentes:
        return pendentes[comando]

    # 🤖 Bots
    if acao == "arquivo":
        return ler_arquivo(comando)

    elif acao == "sistema":
        return executar_comando(comando)

    elif acao == "vagas":
        return "🔎 Bot de vagas ainda será implementado."

    # 🧠 IA (só quando precisa)
    resposta = conversar_com_llm(comando)
    pendentes[comando] = resposta
    return resposta