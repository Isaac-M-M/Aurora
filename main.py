# main.py
import json
import os
from cerebro_llm import conversar_com_llm
from utils import carregar_json, salvar_json

CAMINHO_MEMORIA = "memoria.json"
CAMINHO_PENDENTES = "pendentes.json"
CAMINHO_IDENTIDADE = "identidade.json"

def falar(texto):
    print(f"Aurora: {texto}")

def processar(comando, memoria, pendentes):
    if comando in memoria:
        falar(memoria[comando])
    else:
        resposta = conversar_com_llm(comando)
        if "erro" in resposta.lower():
            falar(resposta)
        else:
            pendentes[comando] = resposta
            falar(resposta)

def aprovar_aprendizados(memoria, pendentes):
    if not pendentes:
        falar("Nenhum aprendizado pendente.")
        return
    for pergunta, resposta in pendentes.items():
        print(f"\nDeseja aprovar este aprendizado?\n🧠 {pergunta} → {resposta}")
        decisao = input("[s]im / [n]ão > ").lower()
        if decisao == "s":
            memoria[pergunta] = resposta
    salvar_json(CAMINHO_MEMORIA, memoria)
    salvar_json(CAMINHO_PENDENTES, {})

def main():
    os.system("cls" if os.name == "nt" else "clear")
    print("🌟 Bem-vindo ao Assistente IA Personalizado 🌟\n")

    memoria = carregar_json(CAMINHO_MEMORIA)
    pendentes = carregar_json(CAMINHO_PENDENTES)

    while True:
        entrada = input("\nEscolha uma opção:\n"
                        "[1] Digitar mensagem\n"
                        "[2] Revisar aprendizados\n"
                        "[0] Sair\n> ")

        if entrada == "1":
            comando = input("Você: ").strip().lower()
            processar(comando, memoria, pendentes)

        elif entrada == "2":
            aprovar_aprendizados(memoria, pendentes)

        elif entrada == "0":
            falar("Até mais!")
            break
        else:
            falar("Opção inválida.")

if __name__ == "__main__":
    main()
