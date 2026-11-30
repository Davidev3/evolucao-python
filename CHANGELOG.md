# Histórico de estudo

Os itens abaixo registram os erros e as correções relatados durante as sessões de prática; não representam uma garantia de que todos os exemplos do repositório estejam livres de erros.

## Erros corrigidos

### Maior de dois

- Igualdade era apresentada como menor → o `else` incluía números iguais → adicionado `elif` para igualdade.
- A comparação usava números fixos → os valores estavam definidos na chamada → substituídos por entradas convertidas com `int(input())`.
- Havia `f` em uma string sem interpolação → prefixo desnecessário → removido o `f`.

### Validação de entrada

- `SyntaxError` com `continue` → a instrução estava fora de um laço → o código foi envolvido em `while True`.
- Texto interrompia `int(input())` → a conversão gera `ValueError` → adicionado `try`/`except ValueError`.
- Tratamento de `TypeError` era desnecessário nesse caso → `input()` devolve uma string → removido esse `except`.

### Faixa etária

- Algumas idades não produziam mensagem e o programa encerrava → havia lacunas nas condições e um `break` ao final → adicionado `else` com aviso e `continue`.
- Faixas tinham lacunas e rótulos incoerentes → limites e descrições precisavam de revisão → limites e rótulos foram revisados.
- Comparação de limites era mais longa → uso separado das comparações → praticada a forma encadeada, como `10 <= x <= 17`.

### Contagem regressiva

- A contagem chegava a 0 → condição de parada incluía zero → ajustada para `>= 1`.
- Zero e números negativos não eram tratados → faltava validação → adicionado teste com `if` e `continue`.

### Calculadora de soma acumulada

- `resultado = a += b` causava `SyntaxError` → `+=` é uma instrução, não uma expressão → usada atualização separada com `+=`.
- Consultar o resultado antes de somar causava `NameError` → `total` ainda não existia → inicializado com zero antes do laço.
- O total anterior era perdido → atribuição simples sobrescrevia o acumulador → usada soma acumulada com `+=`.
- Texto no menu encerrava o programa → `int(input())` gerava `ValueError` → adicionado `try`/`except ValueError`.
- Condições do menu estavam soltas → opções não formavam uma única cadeia → organizadas em `if`/`elif`/`else`.
- Tratamento de `NameError` ficou sem uso → `total` passou a ser inicializado antes do laço → removido o `try`/`except` correspondente.
- Uma entrada inválida poderia deixar uma soma parcial → leituras e soma não eram tratadas juntas → conversões e `+=` reunidos no mesmo `try`.
