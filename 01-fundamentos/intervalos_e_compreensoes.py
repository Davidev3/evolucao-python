even_numbers = list(range(1,100,3))
print(sum(even_numbers))
print(max(even_numbers))
print(min(even_numbers))
print(even_numbers)

# nessa função dizemos a python começar com o valor 2, parar no valor final de 11, e somar 2 a cada print

squares = []
for value in range (1,11):
    # square = value**2
    squares.append(value**2) # adiciona os valores diretamente na lista.

print(squares)

# list comprehension (abragencia de linha)

squares = [value**2 for value in range(1,20)]
print(squares)

# nome descritivo para a lista, insira um colchete de abertura e defina a expressão para os valores que quer armazenar na nova lista.

numero_vinte = []
for contagem in range (1,21):
    print(contagem)

numero_milhao = list(range(1,1_000_001))  # criação de listas com o method list
print(min(numero_milhao))
print(max(numero_milhao))
print(sum(numero_milhao))

numero_impar = list(range(1,20,3))
for impar in numero_impar:
    print(impar)


numero_tres = list(range(3,30,3))
for impar in numero_tres:
    print(impar)

numero_aocubo = list(range(1,20))
for i in numero_aocubo:
    print(i**2(i))


lista_vazia = []
for valor in range(1,10):
    print(valor)
    lista_vazia.append(valor**2)

print(lista_vazia)

alo = [value**2 for value in range(1,20)]
print(alo)


# desafios
for i in range(1,21):
    print(i)


lista = list(range(1, 1000000))
print(lista)

def funcao_amor():
    amor = 0
    while amor <= 10:
      print(f"Contagem de exemplo: {amor}")
      amor += 1


funcao_amor()


import random

def calc():
    frases_colega = [
        "curioso",
        "engracado",
        
    ]
    print(random.choice(frases_colega))


calc()  

roguesss = ["A","X","Z","Q","E","F"]
for rogue in sorted(roguesss):
    print(rogue.title())


# roguesss[:3] é avaliado antes do loop começar e produz uma nova lista (uma cópia rasa). O for só percorre essa lista nova. Por isso qualquer coisa que devolva um iterável serve ali:
# iteravel qualquer objeto que pode ser percorrido item por item, geralmente dentro de um laço de repetição
# for rogue in roguesss[1:]:             # slicing
# for rogue in reversed(roguesss):       # inverte
# for rogue in sorted(roguesss):         # ordena
# for rogue in roguesss[::2]:            # de 2 em 2
# for rogue in [r for r in roguesss if "maromba" in r]:  # filtro

my_foods = ["Pizza", "Hamburguer", "carrot cake", "salada"]
friend_foods = my_foods[:]  # isso diz a python para começar uma lista que começa no primeiro item e termina no ultimo gerando uma copia da lista toda.

my_foods.append("cannolini")
friend_foods.append("suco")

print("My favorites foods are:")
print(my_foods[:])

print("my friend favorite foods are:")
print(friend_foods[:])


