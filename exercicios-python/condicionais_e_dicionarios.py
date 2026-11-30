alien_color = 'red'

if 'green' in alien_color:
    print("Você ganhou 5 pontos!")
else:
    print("Voce acabou de ganhar 10 pontos!")

print("A cor do alien era: " + str(alien_color)) 

alien_color = 'green'

if 'green' in alien_color:
    print("Você ganhou 5 pontos!")
else:
    print("Voce acabou de ganhar 10 pontos!")

print("A cor do alien era: " + str(alien_color)) 

alien_color = 'yellow'

if 'green' in alien_color:
    print("Você ganhou 5 pontos!")
elif 'yellow' in alien_color:
    print("Voce acabou de ganhar 20 pontos")
elif 'red' in alien_color:
    print("Voce acabou de ganhar 15 pontos!")

print("A cor do alien era: " + str(alien_color))    


age = 2

if age <= 2:
    resposta = print("Voce e um bebe!")
elif age <= 4:
    resposta = print("Voce e uma criança")
elif age <= 13:
    resposta = print("Voce e um adolescente")
elif age <= 20:
    resposta = print("Voce e um pre-adolescente!")
elif age <= 65:
    resposta = print("Voce e um adulto!")
else:
    resposta = print("Voce e idoso")

print(age)



requested_toppings = []  # lista vazia: "false"

if requested_toppings:  # lista vazia -> False -> o bloco do if é pulado por inteiro
    for requested_topping in requested_toppings:  # não executa
        print("Adding" + requested_topping + ".")  # não executa
    print("\n We have finished your order.")  # não executa
else:  # como o if foi False, o else roda
    print("Are you sure you want a plan pizza?")  # executa


avaliable_toppings = ["mushrooms", "olives", "green peppers",
                    "pepperoni", "pineapple", "extra cheese"]

requested_toppings = ["mushrooms", "french fries", "extra cheese"]

for requested_topping in requested_toppings:
    if requested_topping in avaliable_toppings:
        print("Adding, " + requested_topping + ".")
    else:
        print("Sorry, we dont have " + requested_topping + ".")




users_login = ["Admin", "PessoaR", "PessoaQ", "IBM"]

if users_login: # Lista com itens -> True 
    for user_login in users_login:
        if user_login == "Admin":
            print("Hello, " + user_login + " Do you want to see the server status?")
        else:
            print("Hello, " + user_login + " Thanks for making login again.")
else:
    print("We need some users.") # Se a lista estiver vazia exibe essa mensagem -> False

current_users = ["PessoaQ", "PessoaK", "PessoaG", "PessoaL", "PessoaM", "PessoaT"]

upper_current_users = [userss.upper() for userss in current_users]

print(upper_current_users)

new_users = ["PessoaL", "PessoaM", "PessoaT", "PessoaC"]

for new_user in new_users:
    if new_user in current_users:
        print(new_user + " This username is not Avaliable.") 
    else:
        print(new_user + " This username is Avaliable.")

numbers = list(range(1,10))

for number in numbers:
    if number == 1:
        print(f"{number}st")
    elif number == 2:
        print(f"{number}st")
    elif number == 3:
        print(f"{number}st")
    else:
        print(f"{number}nd")



frutas = ["Banana", "maca", "uva"]  # lista original

maisculas = [f.upper() for f in frutas]  # comprehension: cria ["BANANA", "MACA", "UVA"]

for fruta in maisculas:
    contador = 0
    while contador < 2:  # 3 voltas; "fruta" guarda um item por vez (mas não é usada abaixo)
        print(maisculas)     # imprime a LISTA INTEIRA a cada volta, não o item
        contador += 1

precos = [10, 25, 40]

descontos = [p * 0.9 for p in precos]

for precos in descontos:
    print(descontos)

numeros = [1,2,3,4,5,6,7,8,9,10]

quadrado = [m ** 2 for m in numeros]

for m in quadrado:
    print(m)


precos_mercado = [15, 20, 30, 40]

descontos = [m * 0.9 for m in precos_mercado]

pagamento = input("Qual seria a forma de pagamento?")

if pagamento == "pix":
    for m in descontos:
        print(m[1])







# --- Criando e lendo um dicionário ---
alien_0 = {'color': 'green', 'points': 5}  # dicionário com 2 pares chave:valor
print("The color of you Alien is " + alien_0['color'] + ' Good game!')  # lê o valor da chave 'color' e concatena na string

# --- Modificando um valor existente ---
alien_0['color'] = 'Yellow'  # chave já existe, então o valor é substituído
print("The color of you Alien is " + alien_0['color'] + ' Good game!')  # agora imprime 'Yellow'

# --- Adicionando novos pares chave:valor ---
alien_0['x_position'] = 0   # chave nova, então é criada
alien_0['y_position'] = 25  # idem

print(alien_0)  # imprime o dicionário inteiro

# --- Acessando valores individuais ---
print(alien_0['color'])
print(alien_0['points'])

new_points = alien_0['points']  # copia o valor (5) para uma variável comum
print("You just earned " + str(new_points) + " Points")  # str() converte int em texto para poder concatenar

# --- Dicionário vazio, preenchido depois ---
alien_1 = {}                  # começa vazio
alien_1['color'] = 'green'    # adiciona pares um a um
alien_1['points'] = 5
print(alien_1)

# --- Dicionário + condicional ---
alien_2 = {'x_position': 0, 'y_position': 0, 'speed': 'fast'}

# if-elif-else decide QUAL número vai para x_increment, conforme a speed
if alien_2['speed'] == 'slow':
    x_increment = 1
elif alien_2['speed'] == 'medium':
    x_increment = 2
else:                 # 'fast' cai aqui
    x_increment = 3

# Lê x_position (0), soma x_increment (3) e grava o resultado (3) na mesma chave
alien_2['x_position'] = alien_2['x_position'] + x_increment

print('x_position: ' + str(alien_2['x_position']))  # str() porque o valor é int

# --- Removendo um par ---
del alien_2['y_position']  # apaga a chave e o valor definitivamente
print(alien_2)             # agora só tem 'x_position' e 'speed'

# --- Dicionário como "tabela de consulta" ---
# Dicionário: chave = nome do participante, valor = linguagem favorita
languages = {
    'PessoaJ': 'Kotlin',
    'PessoaA': 'python',
    'PessoaF': 'Java',
    'PessoaN': 'C',
    'PessoaU': 'python',
    'PessoaS': 'Java',
}

# for name in sorted(languages.keys()):
#     print(name.title() + ', Thank you for taking the poll')

for programming_language in set(sorted(languages.values())):
    print(programming_language.title() 
    + ', Have been mentioned on the dictionary')

# .keys() retorna só as chaves (os nomes). O "not in" verifica se
# 'usuario_teste' NÃO está entre elas, ou seja, não participou da enquete.
if 'usuario_teste' not in languages.keys():
    print('Voce ainda nao participou da enquete.')

# Lista com os nomes dos amigos que queremos saudar
friend = ['PessoaJ', 'PessoaF']

# Percorre cada chave (nome) do dicionário; "name" recebe uma por volta
for name in languages.keys():
    print(name)

    # Aqui o "in" consulta a LISTA friend, não o dicionário:
    # só entra no bloco se o nome atual for de um amigo
    if name in friend:
        # name.title() deixa a primeira letra maiúscula.
        # languages[name] usa a chave para buscar o valor (a linguagem),
        # e .title() também a formata ('python' -> 'Python').
        print('\t Hi ' + name.title() + ' i know your favorite language is: '
        + languages[name].title())



for user, language in languages.items():
    print ('User: ' + user.title() + ' And his favorite language is'
    + language.title() + '.')

# Busca pela chave 'PessoaA'; .title() deixa a primeira letra maiúscula ('Python')
print("A linguagem favorita do PessoaA e: " + languages['PessoaA'].title() + "," + " otima escolha")


# Cria um dicionário vazio. 'carros' é só um nome (etiqueta) apontando para ele.
carros = {}

# 'outros' passa a apontar para o MESMO dicionário (não é uma cópia).
outros = carros

# Aqui o dicionário é MODIFICADO. Como 'carros' e 'outros' apontam
# para o mesmo objeto, as duas variáveis enxergam essas alterações.
carros['LUXO'] = 'BMW'
carros['POPULAR'] = 'TOYOTA'
carros['LUXO'] = 'MERCEDES' # Modificando valor ja existente.
# Aqui é uma REATRIBUIÇÃO: um dicionário novo é criado e 'carros' passa
# a apontar para ele. 'outros' continua apontando para o antigo.
carros = {
    'BARATO': 'CHEVROLET',
    'ESPORTIVO': 'FERRARI',
    'ELETRICO': 'TESLA',
    'CLASSICO': 'FUSCA',
}

print(carros)   # dicionário novo: BARATO, ESPORTIVO, ELETRICO, CLASSICO
print(outros)   # dicionário antigo: {'LUXO': 'BMW', 'POPULAR': 'TOYOTA'}

# Funciona porque 'outros' ainda guarda o dicionário original, com a chave 'LUXO'.
# Se fizéssemos carros['LUXO'], daria KeyError: o dicionário novo não tem essa chave.
print('Você gostaria de um carro de luxo? Temos esta marca: ' + outros['LUXO'] + '.')



usuario = {
    'first_name' : 'PessoaA',
    'last_name' : 'Exemplo',
    'age' : 18,
    'city' : 'Cidade A'
}

print(usuario['first_name'])
print(usuario['last_name'])
print(usuario['age'])
print(usuario['city'])

numeros_favoritos = {
    'PessoaA' : 7,
    'PessoaF' : 777,
    'PessoaI' : 888,
    'pessoa_g' : 111,
    'PessoaV' : 222,
}

print('O numero favorito do PessoaA e: ' + str(numeros_favoritos['PessoaA']))
print('O numero favorito do PessoaF e: ' + str(numeros_favoritos['PessoaF']))
print('O numero favorito do PessoaI e: ' + str(numeros_favoritos['PessoaI']))
print('O numero favorito do pessoa_g e: ' + str(numeros_favoritos['pessoa_g']))
print('O numero favorito do pessoa_v e: ' + str(numeros_favoritos['PessoaV']))


user_0 = {
    'username' : 'PessoaA',
    'lastname' : 'Exemplo',
    'midname': 'SobrenomeB',
}

for key, value in user_0.items():
    # .items() retorna cada par (chave, valor) do dicionário.
    # O for desempacota cada par em duas variáveis: key e value.
    # Nesse exemplo usamos duas variaveis, para armazenar as informações conforme estrutura dos dicionarios.
    # Dicionarios funcionam como chave-valor. Por isso usamos Key, para armazenar o primeiro valor que seria a chave.
    # E usamos value para armazenar o segundo valor que seria o valor.
    print('\nKey: ' + key)
    print('\nValue: ' + value)

glossario = {
    'variável': 'Nome que guarda um valor na memória, como idade = 20.',
    'string': 'Tipo de dado que representa texto, sempre entre aspas. É imutável.',
    'lista': 'Coleção ordenada e mutável de itens, escrita entre colchetes: [1, 2, 3].',
    'tupla': 'Coleção ordenada e imutável de itens, escrita entre parênteses: (1, 2).',
    'dicionário': 'Coleção de pares chave-valor, escrita entre chaves: {"nome": "PessoaA"}.',
    'loop': 'Estrutura que repete um bloco de código, como for e while.',
    'função': 'Bloco de código reutilizável, definido com def, que pode receber e devolver valores.',
    'método': 'Função que pertence a um tipo de objeto e é chamada com ponto, como texto.lower().',
    'condicional': 'Estrutura que executa código só se uma condição for verdadeira: if, elif, else.',
    'índice': 'Posição de um item em uma sequência, começando em 0: lista[0] é o primeiro item.',
}

for item, meaning in glossario.items():
    print('\nItem: ' + item)
    print('\nSignificado: ' + meaning)

rios = {
    'nilo' : 'egito',
    'amazonas': 'Brasil',
    'Yangtze': 'China',
}

for rio in rios.keys():
    if rio == 'nilo':
        print(rio.title() + ":" + ' Esse rio percorre pelo Egito')
    elif rio == 'amazonas':
        print(rio.title() + ":" + ' Esse rio percorre pelo Brasil')
    else:
        print(rio.title() + ":" + ' Esse rio percorre a china!')


# Dicionário das respostas da enquete:
# chave = nome de quem respondeu, valor = linguagem favorita
languages = {
    'PessoaJ': 'Kotlin',
    'PessoaA': 'python',
    'PessoaF': 'Java',
    'PessoaN': 'C',
    'PessoaU': 'python',
    'PessoaS': 'Java',
}

# Lista de quem está tentando responder agora
nomes = ['PessoaA']

# O for percorre a lista nomes, entregando UM nome por volta
for nome in nomes:
    # not in procura 'nome' entre as CHAVES do dicionário.
    # A condição é True quando o nome NÃO está nas respostas.
    if nome not in languages:
        print('Obrigado por responder nossa enquete! ' + nome)
    # Caso contrário, o nome já é uma chave: a pessoa já respondeu
    else:
        print('Voce ja respondeu essa enquete!')


carros = {
    'LUXO' : 'BMW',
    'MEDIO': 'TOYOTA',
    'MEDIO-BAIXO' : 'CHEVROLET',
    'BAIXO': 'CORSA',
    'ECONOMICO': 'KIA SOUL',
}

carro = ['BASICO', 'LUXO', 'MEDIO', 'ESPORTIVO']

for carrao in carro:
    if carrao not in carros:
        print('Esse item precisa ser adicionado a lista, pois nao encontramos no sistema.')
    else:
        print('Esse item esta no sistema. Obrigado por consultar.')







celular = {
    'RICO' : 'IPHONE',
    'MEDIO' : 'SAMSUNG',
    'MEDIO-BAIXO' : 'MOTOROLA',
    'ENTRADA' : 'POSITIVO'
}

marca = ['IPHONE', 'LENOVO', 'MARCA_X', 'SAMSUNG']


for m in marca:
    if m not in celular.values():
        print('Essa marca nao esta na lista')
    else:
        print('Essa ja ta na lista')



# Cada alien é um dicionário: chaves 'color' e 'points', com seus valores
alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'white', 'points': 10}
alien_2 = {'color': 'yellow', 'points': 5}

# Aninhamento: uma LISTA que guarda os três dicionários como itens.
# A lista não copia os dicionários, ela guarda referências a eles.
aliens = [alien_0, alien_1, alien_2]

# Cada volta do for entrega UM item da lista, que aqui é um dicionário inteiro
for alien in aliens:
    print(alien)


aliens = []

for alien_number in range(30):
    new_aliens = {'color' : 'white', 'points': 10}
    aliens.append(new_aliens)

for alien in aliens[:5]:
    print(alien)


print('Total de alienigenas que criamos: ' + str(len(aliens)))

aliens = []

for alien_number in range(0,30):
    new_aliens = {'color' : 'white', 'speed': 'slow', 'points': 10}
    aliens.append(new_aliens)

for alien in aliens[0:10]:
    if alien['color'] == 'white':
        alien['color'] = 'green'
        alien['speed'] = 'fast'
        alien['points'] = 25
    elif alien['color'] == 'yellow':
        alien['color'] = 'red'
        alien['speed'] = 'really fast'
        alien['points'] = 30


for alien in aliens[0:10]:
    print(alien)


languages = {
    'PessoaJ': ['Kotlin'],
    'PessoaA': ['python', 'Java', 'SQL'],
    'PessoaF': ['Java'],
    'PessoaN': ['C'],
    'PessoaU': ['python'],
    'PessoaS': ['Java', 'Js'],
}

for n, l in languages.items():
    print('\n The favorite languages of ' + n )
    for lang in l:
        print('\n' + lang)



people = {
    'Albert' : {
        'first': 'albert',
        'last': 'einstein',
        'location': 'Cidade A',
        'numero-favorito': 222
    },

    'PessoaA': {
        'first': 'PessoaA',
        'last': 'Exemplo',
        'location' : 'Cidade C',
        'numero-favorito': 777
    },

    'PessoaJ' : {
        'first': 'PessoaJ',
        'last' : 'ExemploJ',
        'location': 'Cidade B',
        'numero-favorito': 7
    }
}

for name, user_info in people.items():
    full_name = user_info['first'] + ' ' + user_info['last']
    location = user_info['location']
    numero = user_info['numero-favorito']
    print('\n username: ' + name)
    print('\n' + full_name)
    print('\n' + location)
    print(numero)


pet_a = {'nome': 'pet_a', 'raca': 'gato', 'dono': 'pessoa_a'}
pet_b = {'nome': 'pet_b', 'raca': 'cachorro', 'dono': 'pessoa_o'}
pet_c = {'nome': 'pet_c', 'raca':  'cachorr0o', 'dono': 'pessoa_k'}
pet_d = {'nome': 'pet_d', 'raca': 'cachorro', 'dono': 'pessoa_p'}

pets = [pet_a, pet_b, pet_c, pet_d]


for p in pets:
    nomes = p['dono']
    racas = p['raca']
    nomes_animal = p['nome']
    print( '\nO nome do dono e ' + nomes.title() )
    print( '\nO nome da raca e ' + racas.title() )
    print( '\nO nome do animalzinho e ' + nomes_animal.title())
    print('------------------------')
    
favorites_places = {
     'PessoaA' : ['Lugar A', 'Lugar B', 'Lugar C'],
     'PessoaF' : ['Lugar A', 'Lugar B', 'Lugar C'],
     'PessoaH': ['Lugar A', 'Lugar B', 'Lugar C']
}

for user, place in favorites_places.items():
    print(f'Ola!, {user} Fiquei sabendo que voce gosta dos seguintes lugares:' )
    for p in place:
        print(p)
    