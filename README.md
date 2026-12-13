# Minha evolução em Python

Este repositório reúne exercícios que fiz enquanto aprendia Python. Organizei os arquivos em uma **sequência de estudo**: a numeração das pastas mostra a progressão dos assuntos, não a data exata em que cada arquivo foi escrito.

Os programas são exemplos independentes. Alguns pedem entrada no terminal, imprimem muitos dados ou ainda contêm erros de aprendizado. Mantive esses pontos para registrar a evolução dos exercícios.

## Etapas

| Pasta | Assuntos |
| --- | --- |
| `01-fundamentos` | `range`, listas, fatias, tuplas, compreensões e primeiros exercícios com funções. |
| `02-condicionais-e-dicionarios` | Condições, testes de pertencimento, dicionários e exemplos de decisões. |
| `03-lacos-e-interacao` | Laços `while`, validação de entrada, perguntas ao usuário e funções de saudação. |
| `04-programas-interativos` | Lista de compras e calculadoras usadas pelo terminal. |
| `05-utilitarios` | Exemplo de notificação no Windows. |
| [`06-funcoes-e-modulos`](06-funcoes-e-modulos/README.md) | Primeiro módulo próprio (`pizza.py`), controle de estoque com função, as formas de importar, as regras de imports do PEP 8, a notação de ponto e um pacote de exemplo (`loja/`). |
| [`07-classes`](07-classes/README.md) | Primeira classe (`Dog`): `__init__`, `self`, atributos e métodos. |

## Como explorar

Abra um arquivo de cada vez e leia os comentários junto com o código. Para executar um exemplo no terminal, use Python 3:

```bash
python 04-programas-interativos/lista_de_compras.py
```

Os exemplos de módulos importam arquivos vizinhos, então rode-os de dentro da própria pasta:

```bash
cd 06-funcoes-e-modulos
python importando_modulos.py
```

O arquivo `05-utilitarios/notificacao_windows.py` depende do pacote `winotify` e do Windows. Os outros exemplos usam a biblioteca padrão do Python.

## Estado dos exercícios

Este é um registro de estudos em andamento. Por exemplo, `02-condicionais-e-dicionarios/condicionais_e_adivinhacao.py` ainda tem um `break` fora de um laço e não compila. Em `programas-interativos/numeros.py`, os erros que ainda existem (como usar `magicos` antes de criar a lista) estão marcados com `ATENÇÃO (BUG)` nos comentários. Há também exemplos com erros de execução ou fluxos incompletos. Eles estão aqui para mostrar o processo de aprendizagem, sem promessa de que todos os arquivos executem do início ao fim.

Os dados de exemplo foram anonimizados para publicação. Os arquivos originais de estudo permanecem separados desta pasta.

## Log de estudo

Na sequência das práticas registradas:

1. **Maior de dois:** leitura de inteiros, comparação com `if`/`elif`/`else` e tratamento da igualdade.
2. **Validação de entrada:** repetição com `while True`, `continue` e tratamento de `ValueError`.
3. **Faixa etária:** limites de intervalos, entradas fora das faixas e comparações encadeadas.
4. **Contagem regressiva:** laços, condição de parada em 1 e validação de números positivos.
5. **Calculadora de soma acumulada:** menu, inicialização e atualização de `total`, validação e organização dos blocos `try`/`except`.
6. **Funções que devolvem valores:** `return` (e o `None` implícito), `par_ou_impar`, `get_formatted_city` e argumentos nomeados.
7. **Listas dentro de funções:** a função altera a lista original (as duas variáveis apontam para o mesmo objeto), e uma cópia com `lista[:]` protege a original.
8. **`*args` e `**kwargs`:** quantidade variável de argumentos, reunidos numa tupla (`make_sanduiche`) ou num dicionário (`make_user`, `build_a_car`).
9. **Álbuns no terminal:** `make_album` dentro de um `while` com saída por `"sair"` (`programas-interativos/artistas.py`).
10. **Módulos:** primeiro `import` de um arquivo próprio e estudo do PEP 8 (`06-funcoes-e-modulos`).
11. **Estoque de bebidas:** dicionário alterado dentro de uma função, laço `while` com pergunta de continuar e `continue` para produto inexistente (`06-funcoes-e-modulos/funcoes.py`).
12. **Formas de importar:** `import`, `from ... import`, apelidos com `as` e o `*` (`06-funcoes-e-modulos/modulofuncao.py`).
13. **Classes:** primeira classe, com `__init__`, `self` e métodos (`07-classes`).

As práticas de 1 a 8 estão registradas em `programas-interativos/numeros.py`. Os exercícios antigos estão comentados, e cada bloco tem explicações nos comentários. As pastas `exercicios-python`, `programas-interativos` e `utilitarios` reúnem também cópias dos demais arquivos de estudo; dados pessoais nos exemplos foram substituídos. O histórico de problemas e correções relatados está em [CHANGELOG.md](CHANGELOG.md).
