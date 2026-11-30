age = 21

if age <= 4:
    price = 0
elif age <= 18:
    price = 5
else:
    price = 10

# str(price) converte o número inteiro em texto.
# Isso permite concatená-lo com a mensagem usando o operador +.
# A conversão não altera a variável price, que continua sendo um inteiro.
print("Your ticket is gonna cost $ " + str(price))


requested_topping = ["mushrooms", "extra cheese"]

if "mushrooms" in requested_topping:
    print("adding mushrooms".title())
if "pepperoni" in requested_topping:
    print("adding Pepperoni".title())
if "extra cheese" in requested_topping:
    print("adding extra cheese".title())

print("\n \t Finished your order of pizza")


# Lista com os ingredientes que o cliente pediu.
# Pode ter zero, um ou vários itens ao mesmo tempo.
requested_topping = ["mushrooms", "extra cheese"]

# Cada "if" abaixo é uma pergunta independente: "este item foi pedido?"
# Como não são excludentes, usamos "if" separados (e não "if/elif"),
# para que todos sejam avaliados.

# "in" verifica se a string existe dentro da lista (retorna True/False)
if "mushrooms" in requested_topping:
    # .title() deixa a primeira letra de cada palavra maiúscula:
    # "adding mushrooms" -> "Adding Mushrooms"
    print("adding mushrooms".title())

if "pepperonni" in requested_topping:
    # .title() padroniza a capitalização, independente de como a string foi escrita
    print("adding Pepperoni".title())

# Este if também é avaliado, mesmo que o de "mushrooms" já tenha sido verdadeiro
if "extra cheese" in requested_topping:
    print("adding extra cheese".title())

# "\n" pula uma linha e "\t" insere uma tabulação (recuo).
# Fica fora dos ifs, então sempre executa, independente dos ingredientes pedidos.
print("\n \t Finished your order of pizza")


requested_toppings = ["mushrooms", "extra cheese", "green peppers"]

for requested_topping in requested_toppings:
    if requested_topping == "green peppers":
        print("We are out green peppers, i am sorry!")
    else:
        print("Adding " + requested_topping)

print("\n \t Finished your order of pizza")


# Lista com os ingredientes pedidos (agora no plural, o que combina com o conteúdo:
# uma coleção de itens).
requested_toppings = ["mushrooms", "extra cheese", "green peppers"]

# "for" percorre a lista item por item.
# A cada volta, a variável requested_topping recebe o próximo elemento:
# 1ª volta: "mushrooms" | 2ª: "extra cheese" | 3ª: "green peppers"
# Assim o código funciona para qualquer tamanho de lista, sem um if por ingrediente.
for requested_topping in requested_toppings:

    # "==" compara se o item atual é igual a "green peppers" (retorna True/False).
    # Aqui usamos == (e não "in") porque comparamos UM item com UMA string,
    # não procuramos dentro de uma lista.
    if requested_topping == "green peppers":
        # Caso especial: ingrediente indisponível.
        print("We are out green peppers, i am sorry!")

    # "else" cobre todos os outros ingredientes: qualquer item diferente
    # de "green peppers" cai aqui. É o "todo o resto" que discutimos antes.
    else:
        # "+" concatena strings: "Adding " + "mushrooms" -> "Adding mushrooms"
        # (concatenação exige que os dois lados sejam str)
        print("Adding " + requested_topping)

# Este print está fora do for (sem indentação), então executa uma única vez,
# depois que o loop termina.
# "\n" pula uma linha e "\t" insere uma tabulação.
print("\n \t Finished your order of pizza")


requested_toppings = []

if requested_toppings:
    for requested_topping in requested_toppings:
        print("Adding" + requested_topping)
else:
    print("Are you sure you want a plain pizza?")