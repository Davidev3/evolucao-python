# def numeros_usuario():
#     """Maior de dois: peça dois números e diga qual é o maior (ou se são iguais)."""
#     print("Maior de dois: peça dois números e diga qual é o maior (ou se são iguais).")

#     while True:
#         try:
#             usuario1_resposta = int(input("Digite o primeiro numero: "))
#             usuario2_resposta = int(input("Digite o segundo numero: "))
#         except ValueError:
#             print('Digite apenas numeros.')
#             continue

#         if usuario1_resposta > usuario2_resposta:
#             print(f'O numero {usuario1_resposta} é maior que {usuario2_resposta}')
#         elif usuario1_resposta == usuario2_resposta:
#             print(f'Os dois numeros são iguais.')
#         else:
#             print(f'O numero {usuario1_resposta} é menor que {usuario2_resposta}')

#         break 


# numeros_usuario()

# while True:
#     try:
#         print('Digite sua idade:')
#         idade_usuario = int(input())
#     except ValueError:
#         print('Digite apenas numeros!')
#         continue

#     if idade_usuario >= 1 and idade_usuario <= 17:
#         print(f'Voce é uma crianca com seus {idade_usuario} anos de idade')
#     elif idade_usuario >= 18 and idade_usuario <= 29:
#         print(f'Voce ja é um adolescente com seus {idade_usuario} anos de idade')
#     elif idade_usuario >= 30 and idade_usuario <= 49:
#         print(f'Voce ja é um adulto com seus {idade_usuario} anos de idade')
#     elif idade_usuario >= 50 and idade_usuario <= 100:
#         print(f'Voce ja é um idoso com seus {idade_usuario} anos de idade')
#     else:
#         print('Voce é um vampiro por acaso?, digite uma idade valida.')
#         continue

#     break
# while True:
#     try:
#         contador_usuario = int(input('Digite um numero:'))
#     except (ValueError):
#         print('DIGITE UM NUMERO VALIDO!')
#         continue
    
#     if contador_usuario == 0:
#         print('Não existe contagem do numero 0.')
#         continue
#     if contador_usuario >= 0 and contador_usuario <= 100:
#         while contador_usuario >= 1:
#             print(contador_usuario)
#             contador_usuario -= 1
#         break
#     else:
#         print('nao seja um engracadinho')

desligar_programa = True
print('======BEM VINDO A CALCULADORA======')

total = 0
while desligar_programa:
    print('[1]. Começar conta de adição\n[2]Ver resultado\n[3]Sair.')
    try:
        usuario = int(input('Digite uma opção: '))
    except ValueError:
        print('Digite apenas as opçoes do menu!')
        continue
    if usuario == 1:
        try:
            numero_usuario = int(input('Digite o número: '))
            numero_usuario2 = int(input('Digite o segundo número: '))
            total += numero_usuario + numero_usuario2
        except ValueError:
            print('Digite um número, engraçadinho.')

    elif usuario == 2:
        print(f'\nAqui está o resultado da sua conta: {total}')

    elif usuario == 3:
        print('Obrigado por usar meu programa.')
        desligar_programa = False

    else:
        print('Digite uma opção válida!')