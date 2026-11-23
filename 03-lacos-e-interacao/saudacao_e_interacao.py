# --- Bloco 2/3: Saudação ---
print('\n Hello ' + name + ' We are happy you are using your program in python')

# --- Bloco 3: Par ou ímpar ---
# % retorna o resto da divisão; resto 0 por 2 = par
number = int(input('Tell me a number, and i will tell you its even or odd: '))
if number % 2 == 0:
    print("the number " + str(number) + ' is even')
else:
    print('the number ' + str(number) + ' is odd')

# --- Bloco 4: Concessionária online ---
# Prompt montado em partes com +=
car = 'Hello sir, Welcome to online dealership! '
car += 'Tell us what is the branding you are looking for: '
user = input(car)
print('Let me see if i have a ' + user + '.')

# --- Bloco 5: Restaurante ---
# int() permite comparar numericamente
restaurant = 'We are happy, you back to our restaurant. '
restaurant += 'how many peoples for your dinner tonight: '
user_1 = int(input(restaurant))
if user_1 >= 8:  # 8 ou mais pessoas: precisa esperar
    print('Sorry sir, but i dont have a table for eight, i have to ask you to wait a little.')
else:
    print('i gonna take you for your table!')

# --- Bloco 6: Contagem com while ---
usuario_indice = input("Digite um numero: ")
numeros = int(usuario_indice)
numero = 1  # Contador
while numero <= numeros:
    print(numero)
    numero += 1  # Sem isso, o laço seria infinito



def greet_user(username):
    """Exibe uma saudação simples""" #DocStrings
    print(f'Hello! {username} welcome to my newest function ever!')

greet_user('PessoaA')

def display_message(name):
    """Vou explicar a quem chamar essa função oque estou aprendendo"""
    print(f'Estou aprendendo a como definir funcoes, Os parametros e argumentos! Ola {name}')

display_message('PessoaA')

def favorite_book(tile):
    """"Vou pedir ao usuario que me diga o seu livro favorito e vou exibir, apos passar um parametro"""
    print(f'Meu livro favorito é: {tile}')

favorite_book('Curso intensivo de Python!')