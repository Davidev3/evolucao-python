cars = ["bmw", "audi", "ferrari", "mclaren", "porsche"]

for i in cars:
    if i == "bmw":
        print(i.upper())
    else:
        print(i.title())
    
requested_topping = ["anchovies", "peperonni", " onions"]
print ("anchovies" in requested_topping) #Verifica se uma condição é verdadeira == item esta em lista? 

if requested_topping.strip() != "anchovies":
    print("hold the anchovies!")
else:
    print("Please add the anchovies")



def joguinho():
    answer = 18
    tentativas = 0

    
    while tentativas < 3:
        usuario_reposta = int(input("Digite sua intuicao:"))
        tentativas += 1
        if usuario_reposta == answer:
            print("parabens voce acertou!")
            break
        elif usuario_reposta > answer:
            print("Alto demais...")
        elif usuario_reposta < answer:
            print("Um pouco menos...")
    else:
        print("Acabaram suas tentivas!, Voce perdeu!")
        break
            

    
joguinho()





age1 = 23
age2 = 21

print(age1 <=21 and age2 <=21) #Output: False pois apenas uma das condições é verdadeira. e nessa condição ambos os lados devem ser verdadeiros.

cars = "bmw"
print(cars == "bmw" or cars == "audi") #Output: True pois nessa condição basta uma condição ser atendida como verdadeira. Que o programa exibe True.

pratos_favoritos_colega = ["massa", "pizza", "hamburguer"]

print("massa" in pratos_favoritos_colega) #Verifica se uma condição é verdadeira == item esta em lista? Output: True

pratos_favoritos_colega = ["massa", "pizza", "hamburguer"]

print("salgado" in pratos_favoritos_colega) #Verifica se uma condição é verdadeira == item esta em lista? Output: False. Pois item nao esta na lista.

pratos_que_ela_nao_gosta = "sushi"
prato = "sushi"

if prato not in pratos_que_ela_nao_gosta: #Verifique se esse item NÃO esta na lista. se não estiver da print no resultado. Se estiver nada acontece por não ter outra condição.
    print("Esse ela gosta.")

pratos_que_ela_nao_gosta = "sushi"
prato = "pizza"

if prato not in pratos_que_ela_nao_gosta: #Verifique se esse item NÃO esta na lista. se não estiver da print no resultado. 
    print("Esse ela gosta.")

carssss = "Amw"
print(carssss.lower() == "amw")