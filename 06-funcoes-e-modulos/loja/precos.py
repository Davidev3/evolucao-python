"""Funções de preço da loja de exemplo."""

TAXA_PIX = 0.10   # constante: nome em MAIÚSCULAS, definida depois dos imports


def aplicar_desconto(valor, porcentagem):
    """Devolve o valor com o desconto aplicado (porcentagem de 0 a 1)."""
    return round(valor * (1 - porcentagem), 2)


def preco_no_pix(valor):
    """Devolve o preço com o desconto do Pix."""
    return aplicar_desconto(valor, TAXA_PIX)


def _arredondar(valor):
    """O '_' no início indica uso INTERNO: não é para ser importado de fora."""
    return round(valor, 2)
