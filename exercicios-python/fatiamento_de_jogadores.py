players = ['charles', 'neymar junior', "vini jr", "ronalidnho"]

print("There are the first three players of my list:")
for player in players[0:3]:  #desse modo usamos o fatiamento junto com um laço for
    print(player.title())

print(len(players))
print(players[0:3])

# sem o primeiro indice da lista python inicia automaticamente do inicio da lista
# print(players[:4])
# o mesmo funciona para o começo da lista, omitindo o segundo indice de parada ele termina automaticamente o print ao final da lista
# print(players[0:])