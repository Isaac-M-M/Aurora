# main.py

import os
from utils import carregar_json, salvar_json
from orchestrator import decidir_acao, executar_acao

CAMINHO_MEMORIA = "memoria.json"
CAMINHO_PENDENTES = "pendentes.json"


def falar(texto):
    print(f"\n🤖 Aurora: {texto}")


def aprovar_aprendizados(memoria, pendentes):
    if not pendentes:
        falar("Nenhum aprendizado pendente.")
        return

    for pergunta, resposta in list(pendentes.items()):
        print(f"\n🧠 {pergunta} → {resposta}")
        decisao = input("[s]im / [n]ão > ").lower()

        if decisao == "s":
            memoria[pergunta] = resposta

    salvar_json(CAMINHO_MEMORIA, memoria)
    salvar_json(CAMINHO_PENDENTES, {})
    falar("Aprendizados atualizados!")


def main():
    os.system("cls" if os.name == "nt" else "clear")

    print("🌟 Aurora IA Otimizada 🌟")

    memoria = carregar_json(CAMINHO_MEMORIA)
    pendentes = carregar_json(CAMINHO_PENDENTES)

    while True:
        entrada = input(
            "\n[1] Conversar\n"
            "[2] Revisar aprendizados\n"
            "[0] Sair\n> "
        )

        if entrada == "1":
            comando = input("\nVocê: ").strip().lower()

            acao = decidir_acao(comando)
            resposta = executar_acao(acao, comando, memoria, pendentes)

            falar(resposta)

        elif entrada == "2":
            aprovar_aprendizados(memoria, pendentes)

        elif entrada == "0":
            falar("Até mais!")
            break

        else:
            falar("Opção inválida.")


if __name__ == "__main__":
    main()