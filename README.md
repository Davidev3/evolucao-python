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

## Como explorar

Abra um arquivo de cada vez e leia os comentários junto com o código. Para executar um exemplo no terminal, use Python 3:

```bash
python 04-programas-interativos/lista_de_compras.py
```

O arquivo `05-utilitarios/notificacao_windows.py` depende do pacote `winotify` e do Windows. Os outros exemplos usam a biblioteca padrão do Python.

## Estado dos exercícios

Este é um registro de estudos em andamento. Por exemplo, `02-condicionais-e-dicionarios/condicionais_e_adivinhacao.py` ainda tem um `break` fora de um laço e não compila. Há também exemplos com erros de execução ou fluxos incompletos. Eles estão aqui para mostrar o processo de aprendizagem, sem promessa de que todos os arquivos executem do início ao fim.

Os dados de exemplo foram anonimizados para publicação. Os arquivos originais de estudo permanecem separados desta pasta.

## Log de estudo

Na sequência das práticas registradas:

1. **Maior de dois:** leitura de inteiros, comparação com `if`/`elif`/`else` e tratamento da igualdade.
2. **Validação de entrada:** repetição com `while True`, `continue` e tratamento de `ValueError`.
3. **Faixa etária:** limites de intervalos, entradas fora das faixas e comparações encadeadas.
4. **Contagem regressiva:** laços, condição de parada em 1 e validação de números positivos.
5. **Calculadora de soma acumulada:** menu, inicialização e atualização de `total`, validação e organização dos blocos `try`/`except`.

Essas práticas estão registradas em `programas-interativos/numeros.py`: os exercícios anteriores estão comentados e a calculadora está ativa. As pastas `exercicios-python`, `programas-interativos` e `utilitarios` reúnem também cópias dos demais arquivos de estudo; dados pessoais nos exemplos foram substituídos. O histórico de problemas e correções relatados está em [CHANGELOG.md](CHANGELOG.md).
