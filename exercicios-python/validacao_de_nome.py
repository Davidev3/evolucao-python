# current_number = 0
# while current_number < 10:
#     current_number += 1 
#     if current_number % 2 == 0:
#         continue
#     print(current_number)

# current_number = 0
# while current_number < 10:
#     current_number += 1
#     if current_number % 2 == 0:
#         continue
#     print(current_number)  # ← FORA do if, mas pulado pelo continue quando par


# prompt = "Bem vindo a pizzaria do teu pai!"
# prompt += '\n(Caso queira sair digite "quit" )'
# prompt += '\nAdicione ingredientes a sua pizza: '

# # while True:
# #     ingrediente = input(prompt)

# #     if ingrediente == 'quit':
# #         print('Obrigado por pedir em nossa pizzaria!, Agradecemos a preferencia')
# #         break
# #     else:

# #         print('Adicionando o ingrediente: ' + ingrediente + ' A lista')


# ingrediente = ''  # <--- AQUI ELA É OBRIGATÓRIA!
# while ingrediente != 'quit':
#   ingrediente = input(prompt)
#   if ingrediente != 'quit':
#     print('Adicionando o ingrediente: ' + ingrediente + ' A lista')
#   else:
#     print('Obrigado por realizar seu pedido!')


# prompt = '\nDigite um ingrediente (ou "quit" para sair): '

# while True:
#   ingrediente = input(prompt)

#   if ingrediente == 'quit':
#     break  # Encerra o programa

#   if ingrediente.lower() == 'abacaxi':
#     print('Não colocamos abacaxi na pizza!')
#     continue  # Pula tudo abaixo e volta direto para o início do while (pede outro ingrediente)

#   # Esta linha NÃO será executada se a pessoa digitou "abacaxi"
#   print(f'Adicionando o ingrediente: {ingrediente} à pizza!')



while True:
    qa = input("Digite seu nome para personalizarmos sua experiencia: ").strip()
    
    if qa == 'sair':
        break

    if qa == '':
        print('O nome nao pode estar em branco! Tente novamente.')
        continue
    
    if qa.isdigit():
        print('Your name can´t be a number')
        continue

    print(f'Cliente {qa} Bem vindo!')
    break