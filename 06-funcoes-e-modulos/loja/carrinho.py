"""Carrinho de compras: mostra um IMPORT RELATIVO dentro de um pacote."""

# O ponto no início significa "o pacote em que eu estou" (a pasta loja/).
# É o mesmo que escrever o import absoluto: from loja.precos import preco_no_pix
from .precos import preco_no_pix


def total_do_carrinho(itens):
    """Soma os preços de uma lista de itens (dicionários com 'preco')."""
    return sum(item["preco"] for item in itens)


def total_no_pix(itens):
    """Soma o carrinho e aplica o desconto do Pix."""
    return preco_no_pix(total_do_carrinho(itens))
