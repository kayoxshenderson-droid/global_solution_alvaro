
def mostrar_titulo():
    print(
        r"""
████████╗██╗███╗   ███╗ █████╗  ██████╗     ███╗   ███╗██╗███████╗███████╗██╗ ██████╗ ███╗   ██╗
╚══██╔══╝██║████╗ ████║██╔══██╗██╔═══██╗    ████╗ ████║██║██╔════╝██╔════╝██║██╔═══██╗████╗  ██║
   ██║   ██║██╔████╔██║███████║██║   ██║    ██╔████╔██║██║███████╗███████╗██║██║   ██║██╔██╗ ██║
   ██║   ██║██║╚██╔╝██║██╔══██║██║   ██║    ██║╚██╔╝██║██║╚════██║╚════██║██║██║   ██║██║╚██╗██║
   ██║   ██║██║ ╚═╝ ██║██║  ██║╚██████╔╝    ██║ ╚═╝ ██║██║███████║███████║██║╚██████╔╝██║ ╚████║
   ╚═╝   ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝ ╚═════╝     ╚═╝     ╚═╝╚═╝╚══════╝╚══════╝╚═╝ ╚═════╝ ╚═╝  ╚═══╝
"""
    )


def ler_float(mensagem, minimo=None, maximo=None):
    while True:
        try:
            valor = float(input(mensagem))
            if minimo is not None and valor < minimo:
                print(f"Valor invalido. Digite um numero >= {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"Valor invalido. Digite um numero <= {maximo}.")
                continue
            return valor
        except ValueError:
            print("Entrada invalida. Digite apenas numeros.")


def ler_int(mensagem, valores_validos=None):
    while True:
        try:
            valor = int(input(mensagem))
            if valores_validos is not None and valor not in valores_validos:
                print(f"Valor invalido. Opcoes permitidas: {valores_validos}")
                continue
            return valor
        except ValueError:
            print("Entrada invalida. Digite apenas numeros inteiros.")


def inserir_dados():
    print("\n--- Inserir dados dos sensores ---")
    temperatura = ler_float("Temperatura da nave (°C): ")
    energia = ler_float("Nivel de energia (%): ", 0, 100)
    comunicacao = ler_int("Status da comunicacao (1 = OK, 0 = FALHA): ", [0, 1])

    leitura = {
        "temperatura": temperatura,
        "energia": energia,
        "comunicacao": comunicacao,
    }
    return leitura


def analisar_leitura(leitura):
    alertas = []

    if leitura["temperatura"] > 80:
        alertas.append("ALERTA: Superaquecimento detectado (temperatura > 80°C).")

    if leitura["energia"] < 20:
        alertas.append("ALERTA: Energia baixa (energia < 20%). Ativar economia de energia.")

    if leitura["comunicacao"] == 0:
        alertas.append("ALERTA: Falha de comunicacao (sinal = 0).")

    if not alertas:
        status = "MISSAO ESTAVEL - Nenhum alerta critico."
    else:
        status = "ATENCAO - Existem alertas na missao."

    return status, alertas


def mostrar_status(leitura):
    print("\n--- Status atual da missao ---")
    print(f"Temperatura: {leitura['temperatura']:.1f} °C")
    print(f"Energia: {leitura['energia']:.1f}%")
    print(f"Comunicacao: {'OK' if leitura['comunicacao'] == 1 else 'FALHA'}")

    status, alertas = analisar_leitura(leitura)
    print(f"Status operacional: {status}")

    if alertas:
        print("Alertas:")
        for alerta in alertas:
            print(f"- {alerta}")


def mostrar_historico(historico):
    print("\n--- Historico das leituras ---")
    if not historico:
        print("Nenhuma leitura registrada ainda.")
        return

    for i, leitura in enumerate(historico, start=1):
        status, alertas = analisar_leitura(leitura)
        print(
            f"[{i}] Temp={leitura['temperatura']:.1f}°C | "
            f"Energia={leitura['energia']:.1f}% | "
            f"Comunicacao={'OK' if leitura['comunicacao'] == 1 else 'FALHA'} | "
            f"{status}"
        )
        if alertas:
            for alerta in alertas:
                print(f"    -> {alerta}")


def menu():
    print("\n===== SISTEMA DE MONITORAMENTO ESPACIAL =====")
    print("1 - Inserir dados")
    print("2 - Visualizar status atual")
    print("3 - Executar analise do status atual")
    print("4 - Ver historico das leituras")
    print("5 - Encerrar sistema")
    return input("Escolha uma opcao: ")


def main():
    historico = []
    leitura_atual = None
    mostrar_titulo()

    while True:
        opcao = menu()

        if opcao == "1":
            leitura_atual = inserir_dados()
            historico.append(leitura_atual)
            print("Leitura registrada com sucesso.")

        elif opcao == "2":
            if leitura_atual is None:
                print("Nenhuma leitura atual. Insira dados primeiro.")
            else:
                mostrar_status(leitura_atual)

        elif opcao == "3":
            if leitura_atual is None:
                print("Nenhuma leitura atual. Insira dados primeiro.")
            else:
                status, alertas = analisar_leitura(leitura_atual)
                print("\n--- Analise automatica ---")
                print(status)
                if alertas:
                    for alerta in alertas:
                        print(f"- {alerta}")
                else:
                    print("Tudo operando dentro dos parametros.")

        elif opcao == "4":
            mostrar_historico(historico)

        elif opcao == "5":
            print("Encerrando sistema... Ate logo.")
            break

        else:
            print("Opcao invalida. Tente novamente.")


if __name__ == "__main__":
    main()
