# =============================================================================
# EXERCÍCIOS ANTIGOS (desativados)
# -----------------------------------------------------------------------------
# Os blocos abaixo estão comentados com "#" para não rodarem junto com o resto
# do arquivo. Para testar um deles, selecione o bloco e use Ctrl + ; (no VS Code)
# para tirar os "#" de uma vez.
# =============================================================================


# -----------------------------------------------------------------------------
# EXERCÍCIO 1 - Maior de dois números
# Ideia central: usar while True + try/except para repetir a pergunta até o
# usuário digitar algo válido, e depois comparar os dois números com if/elif/else.
# -----------------------------------------------------------------------------
# def numeros_usuario():
#     """Maior de dois: peça dois números e diga qual é o maior (ou se são iguais)."""
#     print("Maior de dois: peça dois números e diga qual é o maior (ou se são iguais).")
#
#     # while True cria um laço "infinito": ele só termina quando um 'break' é executado.
#     while True:
#         try:
#             # input() SEMPRE devolve texto (str). O int() converte esse texto em número inteiro.
#             # Se o texto não for um número (ex.: "abc"), o int() lança um ValueError.
#             usuario1_resposta = int(input("Digite o primeiro numero: "))
#             usuario2_resposta = int(input("Digite o segundo numero: "))
#         except ValueError:
#             # Cai aqui quando a conversão falha. Em vez de o programa quebrar, avisamos o usuário.
#             print('Digite apenas numeros.')
#             # 'continue' pula o resto do laço e volta para o início do while (pergunta de novo).
#             continue
#
#         # Só chega aqui se os dois números foram digitados corretamente.
#         # O Python testa as condições de cima para baixo e executa APENAS o primeiro bloco verdadeiro.
#         if usuario1_resposta > usuario2_resposta:
#             print(f'O numero {usuario1_resposta} é maior que {usuario2_resposta}')
#         elif usuario1_resposta == usuario2_resposta:   # '==' compara; '=' atribui
#             print(f'Os dois numeros são iguais.')
#         else:
#             # Se não é maior nem igual, só pode ser menor.
#             print(f'O numero {usuario1_resposta} é menor que {usuario2_resposta}')
#
#         # Deu tudo certo: o 'break' encerra o while e a função termina.
#         break
#
#
# # Definir a função (def) não executa nada; ela só roda quando é chamada assim:
# numeros_usuario()


# -----------------------------------------------------------------------------
# EXERCÍCIO 2 - Classificar a idade
# Ideia central: faixas de valores com if/elif. Cada elif só é testado se os
# anteriores forem falsos, então a ordem das condições importa.
# -----------------------------------------------------------------------------
# while True:
#     try:
#         print('Digite sua idade:')
#         idade_usuario = int(input())
#     except ValueError:
#         print('Digite apenas numeros!')
#         continue   # volta ao início do while e pergunta de novo
#
#     # 'idade >= 1 and idade <= 17' também pode ser escrito como '1 <= idade_usuario <= 17'
#     # (o Python permite encadear comparações, e fica mais legível).
#     if idade_usuario >= 1 and idade_usuario <= 17:
#         print(f'Voce é uma crianca com seus {idade_usuario} anos de idade')
#     elif idade_usuario >= 18 and idade_usuario <= 29:
#         print(f'Voce ja é um adolescente com seus {idade_usuario} anos de idade')
#     elif idade_usuario >= 30 and idade_usuario <= 49:
#         print(f'Voce ja é um adulto com seus {idade_usuario} anos de idade')
#     elif idade_usuario >= 50 and idade_usuario <= 100:
#         print(f'Voce ja é um idoso com seus {idade_usuario} anos de idade')
#     else:
#         # Idade fora de todas as faixas (0, negativa ou acima de 100):
#         # avisamos e usamos 'continue' para pedir a idade outra vez.
#         print('Voce é um vampiro por acaso?, digite uma idade valida.')
#         continue
#
#     # Só chega aqui se alguma faixa válida foi encontrada; então encerramos o laço.
#     break


# -----------------------------------------------------------------------------
# EXERCÍCIO 3 - Contagem regressiva
# Ideia central: um while DENTRO de outro while. O de fora valida a entrada;
# o de dentro faz a contagem, diminuindo o número de 1 em 1 até chegar a 1.
# -----------------------------------------------------------------------------
# while True:
#     try:
#         contador_usuario = int(input('Digite um numero:'))
#     except (ValueError):
#         print('DIGITE UM NUMERO VALIDO!')
#         continue
#
#     # Caso especial tratado antes: com 0 não há o que contar.
#     if contador_usuario == 0:
#         print('Não existe contagem do numero 0.')
#         continue
#     # Aceita apenas números entre 0 e 100 (o 0 já foi barrado acima).
#     if contador_usuario >= 0 and contador_usuario <= 100:
#         # Laço interno: imprime e diminui o valor até ele chegar a 0.
#         while contador_usuario >= 1:
#             print(contador_usuario)
#             contador_usuario -= 1   # atalho para: contador_usuario = contador_usuario - 1
#         break   # contagem feita: sai do laço externo
#     else:
#         # Números negativos ou acima de 100 caem aqui; como não há 'break',
#         # o while externo repete e pede outro número.
#         print('nao seja um engracadinho')


# -----------------------------------------------------------------------------
# EXERCÍCIO 4 - Calculadora com menu
# Ideia central: usar uma variável booleana (True/False) como "interruptor" do
# laço. Enquanto ela for True o menu reaparece; ao escolher "Sair" ela vira
# False e o while para na próxima verificação.
# -----------------------------------------------------------------------------
# desligar_programa = True   # obs.: o nome ficaria mais claro como 'programa_ligado'
# print('======BEM VINDO A CALCULADORA======')
#
# # 'total' é criado FORA do laço para não ser zerado a cada volta;
# # assim ele acumula o resultado de todas as contas feitas.
# total = 0
# while desligar_programa:
#     # '\n' é uma quebra de linha dentro do texto: cada opção aparece numa linha.
#     print('[1]. Começar conta de adição\n[2]Ver resultado\n[3]Sair.')
#     try:
#         usuario = int(input('Digite uma opção: '))
#     except ValueError:
#         print('Digite apenas as opçoes do menu!')
#         continue
#     if usuario == 1:
#         # Um try pode estar dentro de um if: aqui protegemos só a leitura dos números.
#         try:
#             numero_usuario = int(input('Digite o número: '))
#             numero_usuario2 = int(input('Digite o segundo número: '))
#             # '+=' soma ao valor que já existe: total = total + (n1 + n2)
#             total += numero_usuario + numero_usuario2
#         except ValueError:
#             print('Digite um número, engraçadinho.')
#
#     elif usuario == 2:
#         print(f'\nAqui está o resultado da sua conta: {total}')
#
#     elif usuario == 3:
#         print('Obrigado por usar meu programa.')
#         # Desliga o "interruptor": na próxima checagem do while a condição é False e o laço acaba.
#         desligar_programa = False
#
#     else:
#         # Qualquer número que não seja 1, 2 ou 3.
#         print('Digite uma opção válida!')


# =============================================================================
# PROGRAMA 1 - Soma acumulada
# -----------------------------------------------------------------------------
# O usuário digita números um a um; a cada número o programa mostra a soma
# parcial. Digitar 0 encerra e mostra o total final.
# Conceitos: acumulador (total += ...), flag booleana para controlar o while,
# e try/except para ignorar entradas que não são números.
# =============================================================================
encerrar_programa = True   # "interruptor" do laço: enquanto True, o programa continua pedindo números
total = 0                  # acumulador: começa em 0 e vai recebendo cada número digitado
print('---Digite numeros, e eu os entregarei com a soma total, a cada numero.')
print('Caso deseja encerrar o programa digite o numero 0.')
while encerrar_programa:
    try:
        soma_usuario = int(input('Digite o numero a começar:'))
        # O 0 funciona como "valor sentinela": um valor especial que sinaliza o fim.
        # Ele é uma boa escolha porque somar 0 não mudaria o total mesmo.
        if soma_usuario == 0:
            encerrar_programa = False   # o while vai parar na próxima verificação
            print('Obrigado por usar meu programa!')
            print(f'O total da sua conta é {total}')
        else:
            total += soma_usuario   # o mesmo que: total = total + soma_usuario
            print(total)            # mostra a soma parcial até aqui
    except ValueError:
        # Se o int() não conseguir converter (ex.: "dez"), o número é ignorado
        # e o laço continua normalmente, sem quebrar o programa.
        print('Digite apenas numeros!')


# =============================================================================
# FUNÇÃO - par_ou_impar
# =============================================================================
def par_ou_impar(numero):
    """Verifica se um número é par.

    Devolve True se o número for PAR e False se for ÍMPAR.

    Como funciona: o operador % devolve o RESTO da divisão.
    Todo número par dividido por 2 tem resto 0 (ex.: 8 % 2 == 0),
    e todo ímpar tem resto 1 (ex.: 7 % 2 == 1).
    A comparação 'numero % 2 == 0' já produz um booleano (True ou False),
    por isso podemos devolvê-la direto, sem precisar de if/else.
    """
    # Obs.: só a PRIMEIRA string logo abaixo do 'def' vira docstring (a documentação
    # que aparece em help(par_ou_impar)). Uma segunda string solta não teria efeito nenhum.
    return numero % 2 == 0

    # Forma alternativa (mais longa), mantida para comparação.
    # Ela usa print() em vez de return: o resultado aparece na tela, mas a função
    # não DEVOLVE True/False, então não daria para usar o resultado em outro if,
    # guardar numa variável etc. Qualquer código depois de um 'return' nunca é executado.
    # if (numero) % 2 == 0:
    #     print("Par")
    # else:
    #     print('impar')
    #
    # return (f'O seu numero e {numero}')


# 7 % 2 == 1, então a comparação dá False -> imprime False.
print(par_ou_impar(7))



# =============================================================================
# FUNÇÃO - get_formatted_city
# =============================================================================
def get_formatted_city(f_country, l_city):
    """Junta país e cidade num único texto, com a inicial de cada palavra em maiúscula.

    Ex.: ('brasil', 'joao Pessoa') -> 'Brasil, Joao Pessoa'
    """
    # O f-string monta o texto 'pais, cidade' e o método .title() coloca em
    # maiúscula a primeira letra de CADA palavra (e minúsculas o resto).
    formatted_parameters = (f'{f_country}, {l_city}').title()

    # Por que precisamos do 'return'? Em Python toda função devolve algum valor.
    # Se você não escreve 'return', o interpretador insere um 'return None'
    # implícito no final da função. Sem ele, o print lá embaixo mostraria "None".
    return formatted_parameters

# Aqui os argumentos são passados por NOME (argumentos nomeados / keyword arguments):
# assim a ordem não importa e fica claro qual valor vai para qual parâmetro.
print(get_formatted_city(f_country='brasil', l_city='joao Pessoa'))
print(get_formatted_city(f_country='united states', l_city='Chicago'))


# =============================================================================
# FUNÇÃO - make_album
# =============================================================================
def make_album(name_artist, album_name, num_faixas):
    """Monta e devolve um dicionário com as informações de um álbum.

    Args:
        name_artist: Nome do artista.
        album_name: Título do álbum.
        num_faixas: Quantidade de faixas do álbum.

    Returns:
        dict: {'artist': ..., 'album': ..., 'numero de faixas': ...}
    """
    # Dicionário = pares chave: valor. As chaves (texto à esquerda) são os
    # "rótulos" usados para buscar cada valor depois, ex.: album['artist'].
    album = {'artist': name_artist, 'album': album_name, 'numero de faixas': num_faixas}
    return album

print('Com esse while voce pode anotar o album de seus cantores favoritos.')
while True:
    name = input('Digite o nome do artista: ')
    albums = input('Digite o nome do album: ')
    # ATENÇÃO: o int() aqui faz o programa quebrar (ValueError) se o usuário
    # digitar "sair" ou qualquer texto. Falta um try/except como nos exercícios acima.
    nums = int(input('Digite o numero de faixas.'))

    # ATENÇÃO (BUG): esta linha gera erro. print() não devolve o texto, devolve None,
    # e None não tem o método .lower() -> AttributeError.
    # O .lower().strip() deveria estar no input(), para padronizar o que o usuário
    # digitou (minúsculas e sem espaços nas pontas), ex.:
    #     name = input('Digite o nome do artista: ').lower().strip()
    print('Se quiser para de usar a funçao digite "sair".').lower().strip()

    # Se qualquer resposta for 'sair', o 'break' interrompe o while.
    if name == 'sair':
        break
    if albums == 'sair':
        break
    # Obs.: esta condição nunca será verdadeira, porque 'nums' é um int
    # e um número nunca é igual ao texto 'sair'.
    if nums == 'sair':
        break

    # Obs.: o print do álbum está FORA do while (abaixo). Por isso ele só roda
    # uma vez, depois do 'break', usando os últimos valores digitados (que
    # incluem o "sair"). Para mostrar cada álbum, ele deveria ficar aqui dentro.

print(make_album(name_artist=name, album_name=albums, num_faixas=nums))


# =============================================================================
# FUNÇÃO - greeting_user (listas passadas para funções)
# =============================================================================
def greeting_user(names, new_name=None):
    """Recebe uma lista de nomes e imprime uma saudação personalizada para cada um.

    Args:
        names: Lista de nomes. ATENÇÃO: a função MODIFICA essa lista original.
        new_name: Nome extra (opcional). Se for informado, é adicionado à lista
            antes das saudações. O valor padrão None significa "não informado".
    """
    # 'if new_name:' é verdadeiro quando new_name tem algum conteúdo.
    # None e '' (texto vazio) são considerados falsos, então o append é pulado.
    if new_name:
        # .append() altera a lista ORIGINAL que foi passada para a função,
        # porque 'names' e 'usernames' apontam para o mesmo objeto (veja o desenho abaixo).
        names.append(new_name)

    # Percorre a lista item por item; a cada volta, 'name' recebe o próximo nome.
    for name in names:
        print(f'Hello!, {name}')

usernames = ['Alex', 'Joao', 'Fabricio']
greeting_user(names=usernames,new_name='perereca')
# A lista original agora também contém 'perereca', prova de que a função alterou o mesmo objeto.
print(usernames)

# Por que a lista de fora mudou? Em Python, passar uma lista para uma função
# NÃO cria uma cópia: o parâmetro 'names' é só um segundo nome (uma "etiqueta")
# para o mesmo objeto na memória:
#
# usernames ──┐
#             ├──► ['Alex', 'Joao', 'Fabricio']
# names ──────┘
#
# Por isso, MUTAR o objeto (append, remove, pop...) é visível dos dois lados.
# Já REATRIBUIR (names = [...]) apenas faz a etiqueta local apontar para outro
# objeto, e a lista original fica intacta. Exemplo que mostra a diferença:

# def mutar(names):
#     names.append('X')    # altera o objeto compartilhado -> a lista de fora muda
#
# def reatribuir(names):
#     names = ['outra']    # só muda para onde o nome LOCAL aponta -> a lista de fora não muda
#
# a = [1, 2]
# mutar(a)
# print(a)  # [1, 2, 'X']
#
# b = [1, 2]
# reatribuir(b)
# print(b)  # [1, 2]


# -----------------------------------------------------------------------------
# Versão antiga (sem funções) do exercício de mover projetos de uma lista para outra.
# A versão com funções está logo abaixo.
# -----------------------------------------------------------------------------
# while uncompleted_projects:   # uma lista com itens vale True; vazia vale False -> o laço para quando esvaziar
#     listacompletada = uncompleted_projects.pop()   # .pop() REMOVE o último item da lista e o devolve; guardamos numa variável temporária
#
#     completed_projects.append(listacompletada)   # o item removido é adicionado ao fim da nova lista
#
# for modelo in completed_projects:   # percorre item por item e imprime uma mensagem personalizada para cada um
#     print(f'We been printed this model: {modelo}')
#
# print(completed_projects)


# =============================================================================
# FUNÇÕES - lista_incompleta e show_completed_models
# Ideia: dividir o trabalho em funções com UMA responsabilidade cada:
# uma move os itens, a outra só exibe o resultado.
# =============================================================================
def lista_incompleta (uncompleted_projects, completed_projects):
    """Move todos os itens de 'uncompleted_projects' para 'completed_projects'.

    As duas listas originais são modificadas: a primeira termina vazia
    e a segunda recebe os itens (em ordem inversa, por causa do .pop()).
    """
    # Enquanto a lista ainda tiver itens (lista não vazia = True)...
    while uncompleted_projects:
        # ...remove o ÚLTIMO item e guarda temporariamente...
        listacompletada = uncompleted_projects.pop()

        # ...e coloca esse item no fim da lista de concluídos.
        completed_projects.append(listacompletada)
    # Obs.: este for repete o que show_completed_models() já faz; poderia ser removido
    # para que esta função cuide apenas de mover os itens.
    for i in completed_projects:
        print(f'We have been printed this project: {i}')


def show_completed_models(completed_projects):
    """Apenas exibe, de forma formatada, cada item da lista de concluídos."""

    for models in completed_projects:
        print(f'We have completed this project: {models}')

uncompleted_projects = ['Garrafa termica', 'Mouse mais leve do mundo', 'Hub Usb']
completed_projects = []   # começa vazia e é preenchida pela função

lista_incompleta(uncompleted_projects, completed_projects)
show_completed_models(completed_projects)
# Depois disso: uncompleted_projects == [] e
# completed_projects == ['Hub Usb', 'Mouse mais leve do mundo', 'Garrafa termica']


# =============================================================================
# FUNÇÕES - make_great e show_magician (modificar lista x usar cópia)
# =============================================================================
def make_great(magicos):
    """Acrescenta ' O grande' a cada nome da lista, modificando-a no lugar (in place)."""
    # range(len(...)) gera os índices 0, 1, 2...; precisamos deles para
    # reatribuir cada posição. Com 'for nome in magicos' só teríamos uma cópia
    # do valor, e alterar 'nome' não mudaria a lista.
    for i in range(len(magicos)):
        # Strings são imutáveis: a concatenação cria uma string NOVA,
        # e a atribuição magicos[i] = ... coloca essa string nova na mesma posição da lista.
        magicos[i] = magicos[i] + ' O grande'
    # Devolve a mesma lista recebida (não uma cópia), já alterada.
    return magicos

# make_great(magicos)   # assim a lista ORIGINAL seria alterada

# magicos[:] é uma "fatia" da lista inteira, ou seja, uma CÓPIA independente.
# A função altera só a cópia, e a lista original 'magicos' continua sem ' O grande'.
# ATENÇÃO (BUG): esta linha usa 'magicos' antes de a lista ser criada (ela só é
# definida mais abaixo), o que gera NameError. A lista 'magicos = [...]' precisa
# vir ANTES desta linha.
lista_separada = make_great(magicos[:])


def show_magician(magicos, lista_separada):
    """Mostra os itens das duas listas: primeiro a cópia modificada, depois a original."""
    # Cópia alterada: nomes com ' O grande'.
    for i in lista_separada:
        print(i)
    # Lista original: nomes sem alteração, provando que a cópia protegeu a original.
    for i in magicos:
        print(f'Os magos mais famosos de todos os tempos sao: {i}')
    # Obs.: esta função é definida mas nunca chamada no arquivo. Para vê-la
    # funcionando: show_magician(magicos, lista_separada)

magicos = ['De oz', 'Harry Potter', 'Prisioneiro de askhaban','Merlin']   # lista usada pelas funções acima (deveria estar antes de make_great(magicos[:]))


# =============================================================================
# *args - número variável de argumentos POSICIONAIS
# =============================================================================
def make_magician(*magicos):
    """Demonstra o *args: aceita qualquer quantidade de argumentos (inclusive nenhum).

    O asterisco faz o Python juntar todos os valores recebidos numa TUPLA
    chamada 'magicos'. Obs.: esse 'magicos' é local da função e não tem
    relação com a lista 'magicos' lá de cima.
    """
    print(magicos)
    print(type(magicos))

# Chamada sem argumentos: imprime () (tupla vazia) e <class 'tuple'>.
make_magician()
# Chamando make_magician('Houdini', 'Copperfield', 'Blaine') o resultado seria:
# ('Houdini', 'Copperfield', 'Blaine')
# <class 'tuple'>



# =============================================================================
# **kwargs - número variável de argumentos NOMEADOS
# =============================================================================
def make_user(firstname, secondname, **user_info):
    """Monta um dicionário com o perfil de um usuário.

    Args:
        firstname: Primeiro nome do usuário.
        secondname: Sobrenome do usuário.
        **user_info: Informações extras quaisquer, passadas como argumentos
            nomeados (ex.: location='São Paulo'). Os dois asteriscos fazem o
            Python reunir todas elas num DICIONÁRIO: o nome do argumento vira
            a chave e o valor vira o valor.

    Returns:
        dict: Perfil com 'firstname', 'secondname' e todas as informações extras.
    """
    profile = {}                       # começa com um dicionário vazio
    profile['firstname'] = firstname   # dicionario['chave'] = valor cria (ou substitui) uma chave
    profile['secondname'] = secondname
    # .items() devolve os pares (chave, valor) de user_info; a cada volta,
    # 'key' e 'value' recebem um par, que é copiado para o profile.
    # (Atalho equivalente: profile.update(user_info))
    for key, value in user_info.items():
        profile[key] = value
    return profile



# Os dois primeiros valores são POSICIONAIS (vão para firstname e secondname,
# pela ordem); todos os nomeados (location, field, dream) caem em **user_info.
build_profile = make_user('ALEX', 'SOUZA',
                         location='Sao Paulo',
                         field='Programming',
                         dream='Work at a big tech')

# Resultado: {'firstname': 'ALEX', 'secondname': 'SOUZA', 'location': 'Sao Paulo', ...}
print(build_profile)


def make_sanduiche(*ingredientes):
    """Recebe qualquer quantidade de ingredientes (*args) e anuncia cada um."""
    # 'ingredientes' é uma tupla com tudo o que foi passado na chamada.
    for i in ingredientes:
        print(f'Adicionando ingredientes ao seu sanduiche: -{i}')
    # Fora do for (indentação menor): roda uma única vez, depois de todos os ingredientes.
    print('Sanduiche pronto!')

make_sanduiche('Pao','queijo','hamburguer','salada','pao')


def build_a_car(brand, modelcar, **optionalargs):
    """Monta um dicionário com as informações de um carro.

    Args:
        brand: Fabricante (obrigatório).
        modelcar: Modelo (obrigatório).
        **optionalargs: Qualquer quantidade de informações extras nomeadas
            (ex.: color='Black'), reunidas pelo Python num dicionário.

    Returns:
        dict: Carro com 'brand', 'modelcar' e todas as informações extras.
    """

    car = {}
    car['brand'] = brand
    car['modelcar'] = modelcar

    # Mesmo padrão do make_user: copia cada par chave/valor extra para o dicionário final.
    for key, value in optionalargs.items():
        car[key] = value
    return car

# Obs.: aqui 'Civic' foi para 'brand' e 'LXS' para 'modelcar', pois a ordem
# posicional define o destino. O mais correto seria build_a_car('Honda', 'Civic', ...).
car = build_a_car('Civic', 'LXS', color='Black', sport='civic SI')

print(car)
