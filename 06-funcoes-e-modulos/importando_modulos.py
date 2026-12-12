"""Formas de importar um módulo, seguindo o PEP 8.

Rode de dentro da pasta 06-funcoes-e-modulos:
    python importando_modulos.py
"""

# --- Ordem do PEP 8: 1) biblioteca padrão, 2) terceiros, 3) seu projeto ---
# Uma linha em branco separa cada grupo.

# 1. Biblioteca padrão (já vem com o Python)
import math
from datetime import date

# 2. Terceiros (instalados com pip) - nenhum neste exemplo.
#    Seria algo como: import requests

# 3. Módulos deste projeto
import pizza                               # importa o MÓDULO inteiro
from pizza import make_pizza               # importa uma FUNÇÃO específica
from pizza import make_pizza as mp         # dá um APELIDO à função
import pizza as p                          # dá um APELIDO ao módulo
import loja.precos                         # caminho com pontos: pacote.modulo
from loja import carrinho                  # traz o módulo de dentro do pacote
from loja.precos import preco_no_pix       # traz a função lá de dentro


def main():
    print("=== 1. Notação de ponto em módulos da biblioteca padrão ===")
    # 'math' é o único nome criado; pi e sqrt são acessados pelo ponto.
    print("math.pi =", math.pi)
    print("math.sqrt(16) =", math.sqrt(16))
    print("Hoje é", date.today())

    print("\n=== 2. Quatro formas de chamar a MESMA função ===")
    pizza.make_pizza("cebola", size="G", flavour="Queijo")   # modulo.funcao
    make_pizza("tomate", size="M", flavour="Calabresa")      # funcao direto
    mp("azeitona", size="P", flavour="Frango")               # apelido da função
    p.make_pizza("milho", size="G", flavour="Portuguesa")    # apelido do módulo

    print("\n=== 3. Notação de ponto em pacotes ===")
    # 'import loja.precos' cria só o nome 'loja'; por isso o caminho é completo.
    print("loja.precos.preco_no_pix(100) =", loja.precos.preco_no_pix(100))
    print("preco_no_pix(100) =", preco_no_pix(100))

    print("\n=== 4. Import relativo (dentro de loja/carrinho.py) ===")
    itens = [{"nome": "Mouse", "preco": 80.0}, {"nome": "Hub USB", "preco": 120.0}]
    print("Total:", carrinho.total_do_carrinho(itens))
    print("Total no Pix:", carrinho.total_no_pix(itens))

    print("\n=== 5. O que existe dentro de um módulo? ===")
    # dir() lista os nomes que podem ser acessados com o ponto.
    publicos = [nome for nome in dir(loja.precos) if not nome.startswith("__")]
    print("dir(loja.precos):", publicos)


# Este bloco só roda quando o arquivo é executado direto (python importando_modulos.py).
# Se outro arquivo fizer 'import importando_modulos', o main() NÃO é chamado.
if __name__ == "__main__":
    main()
