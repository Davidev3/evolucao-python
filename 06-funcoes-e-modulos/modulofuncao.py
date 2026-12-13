# Importa o módulo inteiro. Uso: funcoes.bebida_estoque(). Forma segura.
import funcoes

# Importa só essa função. Uso direto, sem prefixo: bebida_estoque()
from funcoes import bebida_estoque

# Importa a função com apelido. Uso: be()
from funcoes import bebida_estoque as be

# Importa o módulo inteiro com apelido. Uso: fn.bebida_estoque()
import funcoes as fn

# Importa tudo sem prefixo. Perigoso: nomes iguais se sobrescrevem.
from funcoes import *
