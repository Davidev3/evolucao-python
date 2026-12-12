itens_pc = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset", "Decoracao","Planta"]
friends_pc = itens_pc[:]

friends_pc.append("PessoaB")

for i in itens_pc[:]:
    print(i)

for itens in friends_pc[:]:
    print(itens)

# print(friends_pc)
  
print("Os tres primeiros itens da lista:")
print(itens_pc[:3])

print("Os tres itens do meio da lista")
print(itens_pc[2:5])

print("Os tres ultimos itens da lista")
print(itens_pc[-3:]) # pedimos ao programa para exibir os ultimos tres itens da lista.
# print(itens_pc[:-3]) Mostra os itens da lista "Atras" desse indice, Pois pedimos ao programa para exibir do inicio ate esse indice especificado. [inicio:fim].



# Lista com os itens do PC
itens_pc = ["Teclado", "Mouse", "Monitor", "Notebook", "Headset", "Decoracao", "Planta"]

# [:] cria uma COPIA da lista (nao e a mesma lista na memoria)
friends_pc = itens_pc[:]

# Regra do fatiamento: [inicio:fim]
# - o indice "inicio" é INCLUIDO
# - o indice "fim" NAO é incluido
# Indices positivos contam do comeco (0, 1, 2...) e negativos do final (-1, -2, -3...)

# Do inicio ate o indice 3 (sem incluir o 3) -> indices 0, 1 e 2
print("Os tres primeiros itens da lista:")
print(itens_pc[:3])

# Do indice 2 ate o indice 5 (sem incluir o 5) -> indices 2, 3 e 4
print("Os tres itens do meio da lista")
print(itens_pc[2:5])

# Do indice -3 (Headset) ate o final da lista
print("Os tres ultimos itens da lista")
print(itens_pc[-3:])

# A posicao do -3 em relacao aos dois pontos muda o resultado:
# [-3:] -> comeca em -3 e vai ate o FIM       -> ["Headset", "Decoracao", "Planta"]
# [:-3] -> comeca no INICIO e vai ate o -3,
#          sem incluir o proprio -3            -> ["Teclado", "Mouse", "Monitor", "Notebook"]
print("Todos os itens, exceto os tres ultimos:")
print(itens_pc[:-3])

# Prova: as duas partes juntas formam a lista original.
# Isso so da True porque o "fim" nao e incluido (nenhum item se repete)
print(itens_pc[:-3] + itens_pc[-3:] == itens_pc)  # True


pizza = {
    'crust': 'thick',
    'toppings' : ['mushrooms', 'extra cheese']
}

print('You ordered a pizza ' + pizza['crust'] )


for t in pizza['toppings']:
    print('Your toppings: ' + t)