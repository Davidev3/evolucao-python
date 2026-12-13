# 06 · Funções e módulos

Nesta etapa comecei a separar o código em **módulos**: arquivos `.py` que guardam funções e que outros arquivos podem importar. A pasta também resume o que o **PEP 8** (o guia de estilo oficial do Python) diz sobre imports e mostra como funciona a **notação de ponto**.

## Arquivos

| Arquivo | O que mostra |
| --- | --- |
| `pizza.py` | Módulo com a função `make_pizza(*topping, size, flavour)`, que usa `*args` e argumentos só nomeados. |
| `making_pizza.py` | Meu primeiro `import`, agora com apelido: `import pizza as p` e `p.make_pizza(...)`. |
| `funcoes.py` | Controle de estoque de bebidas: um dicionário passado para a função é alterado dentro de um `while`, com `continue` para produto inexistente. |
| `modulofuncao.py` | As cinco formas de importar `funcoes.py`, com um comentário explicando cada uma. |
| `importando_modulos.py` | Todas as formas de importar, organizadas como o PEP 8 pede. |
| `loja/` | Pacote de exemplo para treinar a notação de ponto e o import relativo. |

```text
06-funcoes-e-modulos/
├── pizza.py
├── making_pizza.py
├── funcoes.py
├── modulofuncao.py
├── importando_modulos.py
└── loja/
    ├── __init__.py   ← transforma a pasta em pacote
    ├── precos.py
    └── carrinho.py   ← usa "from .precos import ..."
```

### Como executar

Entre na pasta antes de rodar. O Python procura os módulos importados na pasta do script que está sendo executado.

```bash
cd 06-funcoes-e-modulos
python making_pizza.py
python importando_modulos.py
```

> **O que o `import` faz de verdade:** ele não copia as funções para o seu arquivo. Na primeira vez, o Python **executa** `pizza.py` e cria um objeto-módulo chamado `pizza`. As funções continuam dentro desse objeto, e você as acessa com o ponto: `pizza.make_pizza`.

---

## PEP 8: regras para módulos e imports

### 1. Nomes
- **Módulos:** curtos e em minúsculas. Pode usar underscore: `leitor_csv.py`.
- **Pacotes:** curtos e em minúsculas, de preferência sem underscore: `loja`.
- Não use hífen: `import meu-modulo` dá erro de sintaxe.

### 2. Um import por linha
```python
import os          # ✅
import sys         # ✅
import os, sys     # ❌

from subprocess import Popen, PIPE   # ✅ vários nomes do MESMO módulo
```

### 3. Imports no topo do arquivo
Eles vêm depois da docstring do módulo e antes das constantes e variáveis globais. Se houver `from __future__ import ...`, ele vem primeiro.

### 4. Três grupos, nesta ordem, com uma linha em branco entre eles
```python
# 1. Biblioteca padrão
import json
from datetime import date

# 2. Terceiros (pip)
import requests

# 3. Seu projeto
from loja import carrinho
```
Ferramentas como `isort` e `ruff` organizam isso automaticamente.

### 5. Prefira imports absolutos
```python
from loja.precos import preco_no_pix   # ✅ absoluto (recomendado)
from .precos import preco_no_pix       # ✅ relativo explícito (só dentro de pacotes)
```

### 6. Importando classes
```python
from minhaclasse import MinhaClasse    # forma comum
import minhaclasse                     # se der conflito de nomes...
minhaclasse.MinhaClasse()              # ...use o ponto
```

### 7. Evite o asterisco
`from math import *` esconde de onde vêm os nomes e pode sobrescrever variáveis sem avisar.

### 8. Público e interno
- Use `__all__ = [...]` para declarar a API pública do módulo (veja `loja/__init__.py`).
- Um nome que começa com `_` (como `_arredondar` em `loja/precos.py`) é **interno**.

---

## Notação de ponto

O ponto quer dizer **"o que está dentro de"**.

| Escrita | Significado |
| --- | --- |
| `math.pi` | a variável `pi` dentro do módulo `math` |
| `pizza.make_pizza()` | a função `make_pizza` dentro do módulo `pizza` |
| `loja.precos` | o módulo `precos` dentro do pacote `loja` |
| `loja.precos.preco_no_pix()` | a função dentro do módulo dentro do pacote |
| `from . import x` | import relativo: o pacote **atual** |
| `from .. import x` | import relativo: o pacote **pai** |

**Pegadinha:** `import loja.precos` cria no seu arquivo só o nome `loja`, então você precisa escrever `loja.precos.preco_no_pix()` inteiro. Já `from loja.precos import preco_no_pix` traz o nome final direto.

**Import relativo** só funciona dentro de pacotes. Se você rodar `python loja/carrinho.py`, aparece `ImportError: attempted relative import with no known parent package`. Por isso, o `carrinho.py` é usado por meio do `importando_modulos.py`.

### Apelidos com `as`
```python
import numpy as np                # convenção da comunidade
import matplotlib.pyplot as plt   # o ponto navega e o "as" encurta
```
Use apelidos conhecidos e evite inventar abreviações.

### `if __name__ == "__main__":`
O código dentro desse bloco só roda quando o arquivo é executado direto. Quando outro arquivo o importa, esse trecho é ignorado. Assim, um módulo pode ter exemplos de uso sem que eles rodem a cada import.

**Visto na prática:** `modulofuncao.py` só importa `funcoes.py`, mas ao rodá-lo o programa de estoque começa a pedir vendas. Isso acontece porque a chamada `bebida_estoque(estoque)` está solta no fim de `funcoes.py`, e o `import` executa o arquivo. O programa roda **uma vez só**, mesmo com cinco imports: depois do primeiro, o Python reaproveita o módulo já carregado. Colocar a chamada dentro de `if __name__ == "__main__":` faria o import só trazer a função, sem executar o programa.

**Pontos em aberto em `funcoes.py`:**
- O estoque pode ficar negativo, porque falta checar `estoque[venda] == 0` antes de descontar. Uma versão com essa checagem está comentada no fim do arquivo.
- Os três `if`/`elif` por bebida fazem a mesma coisa que `estoque[venda] -= 1` já faria sozinho.

---

Referência: [PEP 8, seção Imports](https://peps.python.org/pep-0008/#imports)
