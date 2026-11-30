def calculadora_facil():
    print("Calculadora simples e facil de usar!")

    try:
        usuario = float(input("Digite o primeiro numero da conta: "))
        usuario2 = float(input("Digite o segundo numero da conta: "))
    except:
        print("Numero invalido tente novamente!")
        return
     
    operador = input("Digite o operador (/, +, -, *): ")

    if operador == "/":
       resultado = usuario / usuario2
    elif operador == "+":
       resultado = usuario + usuario2
    elif operador == "-":
        resultado = usuario - usuario2
    elif operador == "*":
        resultado = usuario * usuario2
    
    else:
        print("operador invalido!")
    
    resposta = (f"{usuario} {operador} {usuario2}")


    print(f"Sua conta: {resposta} \n foi utilizado o operador: {operador}")
    print(f"Resultado {resultado:.2f}")
    

calculadora_facil()