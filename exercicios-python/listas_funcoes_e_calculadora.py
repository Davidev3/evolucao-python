# ==============================================================
# EXERCÍCIOS DE PYTHON
# ==============================================================


# ==============================================================
# 1) Função com input em loop
# ==============================================================
# def funcaoMessage():
#     while True:
#         simplesMessage = input("Digite uma mensagem (ou 'sair' para encerrar): ")
#         if simplesMessage.lower() == "sair":
#             break
#         print(simplesMessage)

# funcaoMessage()


# ==============================================================
# 2) Strings: concatenação e métodos de caixa (title, upper, lower)
# ==============================================================
# first_name = "pessoa_a"
# second_name = "exemplo"
# full_name = first_name + " " + second_name  # as aspas com espaço abrem espaço no output
# fullMessage = "Hello, " + full_name.title().upper() + "!"
# print("Olá")
# print(fullMessage)

# print("Profissao: \n\tPessoaE\n\tSobrenomeE\n\tprofissional\n\tuniversidade")

# firstName = input("Digite seu nome:")
# userAge = input("Digite sua idade:")
# completeMessage = ("olá " + firstName + " " + "Você tem " + userAge + " " + "Anos!" + " " + "Seja bem vindo ao meu programa em python!".title())
# minuscula = (firstName.lower())
# maiscula = (firstName.upper())
# letraMaiuscula = (firstName.title())

# print(maiscula)
# print(minuscula)
# print(letraMaiuscula)
# print(completeMessage)

# famousPerson = "Billie Elish"
# message = (famousPerson + " certa vez disse: 'Eu sempre fiz o que eu queria e sempre fui exatamente quem eu sou'\n\t" + famousPerson)
# print(message)


# ==============================================================
# 3) Operações matemáticas básicas
# ==============================================================
# print(4 + 4)
# print(2 * 4)
# print(10 - 2)
# print(16 / 2)


# ==============================================================
# 4) Pergunta ao usuário e decisão (28/09/2026)
#    Faz uma pergunta, espera o input, avalia a resposta e decide.
# ==============================================================
# def qaUser():
#     favorite_number = 777
#     user_answer = input("Do you want to see my favorite number? ")
#     if user_answer.lower() in ("no", "i want", "lets"):
#         print("my favorite number is: " + str(favorite_number))
#     elif user_answer.lower() in ("nah", "i do not"):
#         print("Anyway my favorite number is " + str(favorite_number))
#     else:
#         print("Ok, thank you for using my python code")

# qaUser()


# ==============================================================
# 5) Listas em Python (04/10/2026)
# ==============================================================

# --- 5.1) Acessando índices individualmente: exemplo[0] ---
# friends_names = ["pessoa_f", "PessoaG", "PessoaH", "PessoaI", "PessoaD"]
# print("Olá " + friends_names[0].title() + " Sejá bem vindo ao meu programa em python.")
# print("Olá " + friends_names[1].title() + " Sejá bem vindo ao meu programa em python.")
# print("Olá " + friends_names[2].title() + " Sejá bem vindo ao meu programa em python.")
# print("Olá " + friends_names[3].title() + " Sejá bem vindo ao meu programa em python.")
# print("Olá " + friends_names[4].title() + " Sejá bem vindo ao meu programa em python.")
# print(friends_names[0], friends_names[1], friends_names[2], friends_names[3], friends_names[4])

# --- 5.2) Modificando, adicionando e removendo itens ---
# motorcycles = ["Honda", "Yamaha", "iPhone Xr", "Caneta esferografica"]
# print(motorcycles)

# motorcycles[0] = 'Logitech'  # modifica o item de um índice da lista
# print(motorcycles)

# motorcycles.append('MT03')  # adiciona ao final da lista sem alterar os outros elementos
# print(motorcycles)

# motorcycles.insert(0, "Planta")  # adiciona em um índice, movendo os outros itens para a direita
# print(motorcycles)

# popped_motorcycles = motorcycles.pop()  # remove o último item e o devolve
# print(motorcycles)
# print(popped_motorcycles)


# ==============================================================
# 6) Lista de convidados (código ativo)
# ==============================================================

# --- 6.1) Lista inicial ---
invites_sent = ["Convidado A", "Convidado B", "Convidado C", "ConvidadoD"]
print("Temos o total de: ", len(invites_sent), "convidados")

# --- 6.2) Substituindo um convidado ---
# print("Infelizmente o convidado " + invites_sent[2] + " Não podera participar do jantar.")
# del invites_sent[2]
# invites_sent.insert(2, "Convidado C")

# --- 6.3) Anunciando os convidados ---
# nomes = ", ".join(invites_sent)  # .join() concatena strings usando o separador
# print(f"\nMeus queridos convidados {nomes}. Achei uma mesa maior, irei convidar mais pessoas...")

# --- 6.4) Adicionando mais convidados ---
# invites_sent.insert(0, "Nossa senhora")
# invites_sent.insert(3, "hgvk")
# invites_sent.append("wiaund")

# --- 6.5) Desconvidando (pop) ---
# print(invites_sent)
# print("Infelizmente vou ter que te desconvidar... " + invites_sent[-1])
# invites_sent.pop()
# print("Infelizmente vou ter que te desconvidar... " + invites_sent[5])
# invites_sent.pop()
# print(invites_sent)
# print("Infelizmente vou ter que te desconvidar... " + invites_sent[4])
# invites_sent.pop()
# print("Infelizmente vou ter que te desconvidar... " + invites_sent[3])
# invites_sent.pop()
# print(invites_sent)

# --- 6.6) Removendo os restantes (del) ---
# del invites_sent[0]
# del invites_sent[1]
# del invites_sent[-1]
# print(invites_sent)


# ==============================================================
# Trechos antigos da seção 6 (comentados)
# ==============================================================
# print("\nEu te amo " + invites_sent[-1])
# print("\nEu te amo " + invites_sent[0])
# print("\nEu te amo " + invites_sent[1])
# print("\nEu te amo " + invites_sent[2])

# print("Meus queridos convidados " + invites_sent[0] + " " + invites_sent[1] + " " + invites_sent[2] + " " + invites_sent[3] + " "" Achei uma mesa maior, irei convidar mais pessoas...")

# print("\nEu te amo " + invites_sent[0] + " obrigado por me proporcionar a vida que tenho.")
# print("\nEu te amo " + invites_sent[1] + " obrigado por me proporcionar a vida que tenho.")
# print("\nEu te amo " + invites_sent[2] + " obrigado por me proporcionar a vida que tenho.")
# print("\nEu te amo " + invites_sent[3] + " obrigado por me proporcionar a vida que tenho.")
# print("\nEu te amo " + invites_sent[4])
# print("\nEu te amo " + invites_sent[-1])


# messi = "GOAT"
# ronaldo = messi
# messi = "Legend"

# print(ronaldo)


# codigo feito dia 10/10 Sem nenhum tipo de ajuda de IA
# def resposta_usuario():
#     usuario = input("Gostaria de ver o programa? ").strip().lower()

#     if usuario in ("quero", "sim", "bora"):
#         print("Certo, obrigado por usar meu programa.")
    
#         resposta_jogo = input("\n Quero te apresentar um joguinho quer ver? ").strip().lower()
#         if resposta_jogo in ("SIM","quero", "gostaria"):
#             print("Obrigado por jogar!")
    
#         elif resposta_jogo in ("nao", "nao quero"):
#             print("\n \tTudo bem fica pra proxima vez!")

#     else:
#         print("\n \t Obrigado por responder :(")


# resposta_usuario()

# cars = ["bmw", "audi", "volkswagen", "toyota", "ford"]
# print(len(cars)) # method que descobre o tamanho de uma lista.
# cars.sort() # cars.sort(reverse=true) ordena a lista em ordem alfabetica inversa.
# print(cars)
# cars.sort(reverse=True)
# print(cars)

# print("\n \t Here is the original list")
# print(cars)

# print("\n \t Here is the sorted list")
# print(sorted(cars))


# cars.reverse() #simplesmente inverte a lista.
# print(cars)


favorite_places = ["italia", "paris", "united states","portugal", "europa","londres"]
print("\n \tLista ordenada alfabeticamente: ", sorted(favorite_places))
print("\n \tLista originalmente escrita na memoria:", favorite_places)
favorite_places.reverse()
print("\n \tLista invertida: ", favorite_places)
favorite_places.reverse()
print("\n \t Lista invertida novamente voltando a seu estado original: ", favorite_places)
favorite_places.sort()
print("\n \t Lista ordenada alfabeticamente de modo definitivo na memoria: ", favorite_places)

inventario = [
    "espada",
    "escudo",
    "pocao",
    "lanterna"
]

for i in inventario:
    print(i)

# Nesse codigo aprendi a dar print item por item. for para cada item no inventario print.

def soluction():
    nums = [6, 7, 2, 11, 15]
    target = 9

    for indice, num in enumerate(nums):
        for outro_indice in range(indice + 1, len(nums)):
            if num + nums[outro_indice] == target:
                return [indice, outro_indice]

print(soluction())  

motorcycles = ["honda", "yamaha", "suzuki"]
motorcycles.sort()
print(motorcycles)

pessoas = ["logitech", "akko", "lenovo", "Alexa"]
print(pessoas[3])


magicians = ["Magico de oz", "Harry potter", "Padrinhos  magicos"]

for magician in magicians:
    print(magician)



# codigo feito em 12/10/2026

vida = 10

while vida <= 90:
      print("vida baixa")
      vida += 10
      if vida >= 100:
        print("vida alta")



def calculadora_facil():
    print("Calculadora Fácil!")

    try:
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Entrada inválida. Digite apenas números.")
        return

    operador = input("Digite o operador (+, -, *, /): ").strip()

    if operador == "+":
        resultado = numero1 + numero2
    elif operador == "-":
        resultado = numero1 - numero2
    elif operador == "*":
        resultado = numero1 * numero2
    elif operador == "/":
        if numero2 == 0:
            print("Não é possível dividir por zero.")
            return

        resultado = numero1 / numero2
    else:
        print("Operador inválido.")
        return

    print(f"{numero1} {operador} {numero2} = {resultado}")
    print("Obrigado por usar a calculadora!")


calculadora_facil()


informacoes = [
    "PessoaA",
    "Cidade A",
    "Python",
    "Desenvolvedor",
    "Banana",          
    "Computador",
    "Brasil",
    "Estudante",
    "Cafe"
]

for inf in informacoes:
    print(inf.title() + ", that was a great trick!" ) #Para usar methods seguimos a logica de chamar o metodo depois do objeto objeto.metodo()



pizzas = ["Pepperoni", "Moda da casa", "Mussarela", "Bacon", "Portuguesa"]

for pizza in pizzas:
    print(f"\n Eu gosto de pizza de {pizza.title()}")

print("\t \n Eu realmente gosto muito de pizza, principalmente a moda da casa do Bobbis pizza!, porem nao posso negar que pizza me deixa mal...")
