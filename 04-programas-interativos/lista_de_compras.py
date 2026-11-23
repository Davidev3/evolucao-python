lista_ativa = True  # Flag de controle: enquanto for True, o laço while continua rodando
lista_compras = []  # Lista que será manipulada pelo programa (adicionar, remover, exibir)
print('=== LISTA DE COMPRAS ===')
while lista_ativa:
    try:  # Tenta executar o bloco; se ocorrer ValueError, salta para o except
        print('1.Adicionar item\n2.Remover item\n3.Ver lista\n4.Sair')
        escolha = int(input('Escolha uma opção: '))  # Gera ValueError se a entrada não for um número inteiro
    except ValueError:  # Executa apenas se a conversão para int falhou (ex.: "abc" ou vazio)
        print('O item digitado deve ser uma das opçoes na lista: ')
        continue  # Pula o resto desta iteração e volta ao início do while, mostrando o menu de novo

    if escolha == 1:
        adicionar_usuario = str(input('Digite o item a adicionar: ')).strip().lower()  # strip remove espaços nas pontas; lower padroniza em minúsculas
        if adicionar_usuario not in lista_compras:  # Validação: evita itens duplicados
            print(f'Item adicionado a lista: {adicionar_usuario}')
            lista_compras.append(adicionar_usuario)  # Insere o item no final da lista
        else:
            print('O item ja existe na lista!')

    elif escolha == 2:
        remover_usuario = str(input('Digite o item a remover: ')).strip().lower()
        if remover_usuario in lista_compras:  # Validação: remove() gera ValueError se o item não existir
            lista_compras.remove(remover_usuario)  # Remove a primeira ocorrência do valor (não do índice)
            print(f'\n Item "{remover_usuario}" removido com sucesso!')
        else:
            print('O item digitado nao existe na lista!')

    elif escolha == 3:
        print(f'Segue sua lista de compras: \n{lista_compras}\n ')

    elif escolha == 4:
        print('Programa encerrado, Boas compras!')
        lista_ativa = False  # Faz a condição do while falhar; o laço termina após esta iteração

    else:  # Pertence ao if/elif: roda quando nenhuma das opções acima (1 a 4) foi escolhida
        print('Opção inválida! Escolha um número de 1 a 4.\n')