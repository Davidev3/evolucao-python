"""Pacote de exemplo para estudar imports e a notação de ponto.

O arquivo __init__.py transforma a pasta 'loja' em um PACOTE: assim o
Python permite escrever 'import loja' e 'from loja import precos'.

Estrutura:
    loja/
    ├── __init__.py   <- este arquivo
    ├── precos.py     <- funções de preço
    └── carrinho.py   <- usa precos.py com um import relativo (from . import ...)
"""

# __all__ define o que é "público" no pacote: é o que 'from loja import *'
# traria. (O PEP 8 recomenda evitar o '*', mas declarar __all__ documenta a API.)
__all__ = ["precos", "carrinho"]
