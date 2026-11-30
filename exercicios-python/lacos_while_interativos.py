uncofirmed_user = ['PessoaA', 'PessoaB', 'PessoaC', 'PessoaD']
verify_users = [] #Uma lista vazia em python é considerada false, enquanto uma que contem itens é considerada verdadeira.

# Então esse while roda, ate que a condição seja false, ou nesse caso a lista esteja vazia. Esse é o sentido do laço.
while uncofirmed_user:
    current_users = uncofirmed_user.pop() #A funçao pop remove os usuarios um de cada vez.

    print(f'Verifying user: {current_users}') #Aqui chamo cada item individualmente por meio da variavel temporaria.
    verify_users.append(current_users)


print(f'The following users have been verified: ')
for verify_user in verify_users:
    print(verify_user) 


pets = ['dog', 'cat', 'cat', 'cat', 'horse', 'lizard', 'dog']
pets_2 = []

while pets:
    transferir = pets.pop()

    print(f'\n Transferindo animais para a outra lista: {transferir}')
    pets_2.append(transferir)

print(f'\n Animais que foram transferidos: {transferir}')
for pet in pets_2:
    print(pet)

print(f'lista pets_2: agora é igual a: {pets_2}' )
print(f'Agora a lista original é igual a: {pets}')


while 'cat' in pets_2:
    pets_2.remove('cat')

print(f'removendo o seguinte item da lista: "cat" ')
print(pets_2)


respostas = {} #Formato Key:Value

# # 2. Flag (bandeira/sinalizador) que controla se o laço deve continuar rodando
pesquisa_ativa = True

# # O laço roda enquanto a bandeira for True
while pesquisa_ativa:

    nome = input('What is your name?: ').strip().title()
    resposta = input('What mountain would you like to climb today?: ')

    # =========================================================================
    # PARTE MAIS IMPORTANTE: Vincula a chave (nome) ao seu valor (resposta)
    # =========================================================================
    respostas[nome] = resposta

    # Pergunta se outra pessoa quer responder e converte a resposta para minúsculas (.lower())
    repeat = input('Would you like another person to respond? (yes/no): ')

    # Se o usuário disser 'no', desligamos a bandeira (pesquisa_ativa vira False)
    if repeat == 'no':
        pesquisa_ativa = False

# # Esta parte só roda DEPOIS que o laço while terminar (quando pesquisa_ativa for False):
print('\n---- Poll Results ----')

# O método .items() desempacota o dicionário entregando a chave (nome) e o valor (resposta) ao mesmo tempo
for nome, resposta in respostas.items():
    print(f'{nome} would like to climb {resposta}.')


sandwiches_order = ['BigMac', 'Mcmelt', 'Xsalada', 'Xbacon', 'Xegg', 'PastramiBurguer','PastramiBurguer', 'PastramiBurguer']
done_orders = []

print('Prezado cliente, Infelizmente estamos sem sanduiche'
      ' de Pastrami No cardapio.')
while 'PastramiBurguer' in sandwiches_order:
    sandwiches_order.remove('PastramiBurguer')
while sandwiches_order:
    trans = sandwiches_order.pop()

    print(f'Preparamos seu sanduiche de: {trans}')
    done_orders.append(trans)

print('----CARDAPIO PRONTO----')
for trans in done_orders:
    print(trans)


respostas = {}
pesquisa_ativa = True

while pesquisa_ativa:
    nome = input('Qual seu nome? ').title()
    ferias = input('Qual seu sonho de viagem? ').title()

    respostas[nome] = ferias
    continuar = input('Gostaria de responder a pesquisa mais uma vez? (yes/no): ')
    if continuar == 'no':
        pesquisa_ativa = False

print('----POLL RESULTS----:')
for nome, ferias in respostas.items():
    print(f'{nome} Gostaria de viajar para: {ferias}')


import random 

numero_adivinhar = random.randint(1,100)
tentativas = 0
print(numero_adivinhar)
while tentativas < 5:
    adivinha_usuario = ('==== Jogo Da Adivinhação ====')
    print('Tente adivinhar o numero entre 1 e 100!')

    palpite_usuario = int(input('Digite seu palpite:'))
    tentativas += 1

    if palpite_usuario < numero_adivinhar:
        print(f'O numero é MAIOR que {palpite_usuario}')

    elif palpite_usuario > numero_adivinhar:
        print(f'O numero é MENOR que {palpite_usuario}')
    
    elif palpite_usuario == numero_adivinhar:
        print(f'PARABENS! voce acertou, o numero era: {numero_adivinhar} e voce acertou em: {tentativas} tentativas.')
        break
