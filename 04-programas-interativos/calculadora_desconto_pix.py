def calculadora():
    precos_mercado = [15, 20, 30, 40]

    # Calcula o preço final com 10% de desconto.
    precos_com_desconto = [preco * 0.9 for preco in precos_mercado]

    while True:
        pagamento = input("Qual seria a forma de pagamento? ").strip().lower()

        if pagamento == "pix":
            break

        print("O desconto está disponível para pagamentos via Pix.")


    while True:
        try:
            indice = int(input(f"Qual produto (0 a {ultimo_indice})? "))
        except ValueError:
            print("Digite um número inteiro.")

            # continue
            # Se estivesse ativo, voltaria ao início deste while
            # e pediria o produto novamente.
        else:
            # Este bloco só roda se int() conseguir converter a entrada.
            if 0 <= indice <= ultimo_indice:
                preco_original = precos_mercado[indice]
                # Cria variavel afim de mostrar o preco final ao 
                preco_final = precos_com_desconto[indice]
                print(f"Produto {indice} Preco original: {preco_original} | Preço com desconto: R$ {preco_final:.2f}")
                break

            print(f"Escolha um produto de 0 a {ultimo_indice}.")

        # Ao chegar ao fim do while, o programa pede o produto novamente.


calculadora()