estoque = {'brahma': 10, 'heineken': 10, 'amarula': 1}

def bebida_estoque(estoque):
    """Essa função tem como parametro uma lista, e exerce a função de manipulação
    fazendo a subtração de valores, para controle de estoque."""
    continuar = True 
    while continuar:
        
        venda = input('Qual produto foi vendido: ').strip().lower()
        if venda not in estoque:
            print('Produto nao encontrado:')
            continue
        if venda == 'brahma':
            estoque[venda] -= 1
        elif venda == 'heineken':
            estoque[venda] -= 1
        elif venda == 'amarula':
            estoque[venda] -= 1
        
        print(f'Produto vendido: {venda}')
    
        usuario_resposta = input('Gostaria de incluir mais alguma venda? (s/n)').strip().lower()
        if usuario_resposta == 'n':
            print('Tudo bem! Obrigado por usar nosso programa de estoque!')
            continuar = False

    # if venda not in estoque:
    #     print('Produto nao encontrado')
    # elif estoque[venda] == 0:
    #     print(f'{venda.title()} esta sem estoque')
    # else:
    #     estoque[venda] -= 1


bebida_estoque(estoque)
print(estoque)  