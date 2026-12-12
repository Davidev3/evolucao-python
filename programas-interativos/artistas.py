    
def make_album(name_artist, album_name, num_faixas):
    """a funçao deve aceitar o nome de um artista e o titulo de um album e deve devolver um dicionario contendo essas duas informaçoes"""
    album = {'artist': name_artist, 'album': album_name, 'numero de faixas': num_faixas}
    return album

print('Com esse while voce pode anotar o album de seus cantores favoritos.')
print('Se quiser para de usar a funçao digite "sair".')

while True:
    name = input('Digite o nome do artista: ')
    if name == 'sair':
        break
    albums = input('Digite o nome do album: ')
    if albums == 'sair':
        break
    nums = input('Digite o numero de faixas:')
    if nums == 'sair':
        break
    print('Digite "sair" para parar de usar a funçao.')
    try:
        print(make_album(name_artist=name, album_name=albums, num_faixas=nums))
    except NameError:
        print('Voce deixou de digitar um valor.')

    