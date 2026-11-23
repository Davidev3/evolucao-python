dimensions = (200, 50) #Tuplas.
# dimensions[1] = 300 #Erro por tentar alterar um objeto em uma tupla. 
print(dimensions[0])

for dimension in dimensions:
    print(dimension)

# Não podemos alterar uma tupla, mas podemos reatribuir valores a ela.   ou redefinir a tupla.

dimensions = (400, 200, 300, 100)
for dimesinonsos in dimensions:
    print(dimesinonsos)


prato_comida = ("Strogonff", "File mignon", "Picanha", "Frango")
print("Temos os seguintes pratos no Menu:")
for prato in prato_comida:
    print(prato)

# prato_comida[1] = "Macarrao" # Erro proposital. Alterando tupla. 

prato_comida = ("Strogonff", "File mignon", "Picanha", "Frango", "Macarrao", "Salada") #redefinindo uma tupla. Da forma correta.
print("Menu atualizado do nosso restaurante:")
for prato in prato_comida:
    print(prato)