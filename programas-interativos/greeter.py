# --- Saudação ---
print('\n Hello ' + name + ' We are happy you are using your program in python')

# --- Bloco 3: Par ou ímpar ---
number = int(input('Tell me a number, and i will tell you its even or odd: '))

# O operador % calcula o resto da divisão. Se o resto por 2 for zero, o número é par.
if number % 2 == 0:
    print("the number " + str(number) + ' is even')
else:
    print('the number ' + str(number) + ' is odd')

# --- Bloco 4: Concessionária online ---
car = 'Hello sir, Welcome to online dealership! '
# Com strings, += acrescenta o novo texto ao final do texto existente.
car += 'Tell us what is the branding you are looking for: '
user = input(car)
print('Let me see if i have a ' + user + '.')

# --- Bloco 5: Restaurante ---
restaurant = 'We are happy, you back to our restaurant. '
restaurant += 'how many peoples for your dinner tonight: '

# input() retorna texto. int() converte a resposta para um inteiro antes da comparação.
user_1 = int(input(restaurant))
if user_1 >= 8:
    print('Sorry sir, but i dont have a table for eight, i have to ask you to wait a little.')
else:
    print('i gonna take you for your table!')

# --- Bloco 6: Contagem com while ---
usuario_indice = input("Digite um numero: ")
numeros = int(usuario_indice)
numero = 1

while numero <= numeros:
    print(numero)
    numero += 1  # Avança o contador até ele ultrapassar o limite.


# --- Funções ---
def greet_user(username):
    """Exibe uma saudação com o nome recebido."""
    print(f'Hello! {username} welcome to my newest function ever!')


greet_user('Alex')


def display_message(name):
    """Exibe uma mensagem sobre o estudo de funções e saúda a pessoa pelo nome."""
    print(f'Estou aprendendo a como definir funcoes, Os parametros e argumentos! Ola {name}')


display_message('Alex')


def favorite_book(title):
    """Exibe o título do livro favorito recebido na chamada."""
    print(f'Meu livro favorito é: {title}')


# title é o parâmetro. A string passada na chamada é o argumento.
favorite_book('Curso intensivo de Python!')


def describe_pets(pet_name, pet_type):
    """Exibe o nome e o tipo do animal de estimação."""
    print(f'My pets name is {pet_name}')
    print(f'And he is a {pet_type}')


# Argumentos nomeados indicam a qual parâmetro cada valor corresponde.
describe_pets(pet_name='Rex', pet_type='Dog')


def make_shirt(estampa_shirt='I love Python', shirt_size='G'):
    """Exibe a estampa e o tamanho da camiseta."""
    print(f'Nice shirt! your size is : {shirt_size}, and your estampa is: {estampa_shirt}')


# Os argumentos desta chamada substituem os valores padrão da função.
make_shirt(estampa_shirt='Eu amo python fi', shirt_size='M')

def describe_city(name_city, name_country='Brasil'):
    print(f'{name_city} is located on: {name_country}')


describe_city(name_city='joao Pessoa')


def dobro(x):
    return x * 2 # O return encerra a função e entrega um valor para quem a chamou.

dobro(5)          # devolveu 10, mas ninguém guardou: o valor se perde
r = dobro(5)      # r guarda o 10
print(dobro(5))   # o 10 é usado na hora pelo print e depois some


def register_formatted(first_name, second_name, mid_name=''): #Python interpreta strings vazias como True 
    #uma string vazia é quando nao se tem nenhum caracter e é definida com uma ou duas aspas, validada como um tipo str(string).
    if mid_name:
        full_name = 'That is a fucking good Name ' +  first_name + " " + mid_name + " " + second_name
        return full_name.title() # Coloquei o comando dentro de uma variavel para que pudesse atribuir methods, para formatação.
    else:
        full_name = full_name = 'That is a fucking good Name ' +  first_name + " " + second_name
        return full_name.title().rstrip()
full_names = register_formatted(first_name='Alex', second_name='Souza')
print(full_names)

def build_person(first_name, middle_name, age=''):
    """Devolve um dicionario com informações da pessoa"""
    person = {'first': first_name, 'middle': middle_name}
    if age:
        person['age'] = age
    return person


persona = build_person('Alex', 'Silva', age = 18)
print(persona)

