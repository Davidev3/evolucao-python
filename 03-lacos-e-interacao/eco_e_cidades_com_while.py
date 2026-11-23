
# prompt = 'Tell me something, and i will repeat it for you! '
# prompt += '\n Enter quit, if you want to stop the program: '

# message = ""
# while message != 'quit':
#     message = input(prompt)
#     print(message)
#     if message == 'quit':
#         print('Goodbye!')
    


prompt = 'Tell me something, and i will repeat it for you! '
prompt += '\n Enter quit, if you want to stop the program: '
active = True
message = ''
while active:
    message = input(prompt)
    if message == 'quit':
        active = False
        print('Goodbye!')
    else:
        print(message)



mensagem_usuario = '(Enter quit if you want to end the program)'
mensagem_usuario += '\n Tell me your favorite city: '
# Quando um laço while começa com while true
# o programa executara indefinidamente a menos que
# uma instrução break seja atingida.
city = ''
while True:
    city = input(mensagem_usuario)

    if city == 'quit':
        break
    else:
        print('That is a nice city! ' + city + ' Its my favorite too.')

