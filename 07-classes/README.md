# 07 · Classes

Começo da programação orientada a objetos.

| Arquivo | O que mostra |
| --- | --- |
| `classes.py` | Classe `Dog` com o método `__init__` (atributos `name` e `age`) e os métodos `sit()` e `roll_over()`. |

## Ideias principais

- **Classe** é o molde, e **instância** é cada objeto criado a partir dele: `meu_cachorro = Dog('rex', 3)`.
- **`__init__`** roda automaticamente quando uma instância é criada e guarda os dados iniciais.
- **`self`** é a própria instância. `self.name = name` guarda o valor recebido *dentro* do objeto, para os outros métodos usarem.
- Atributos e métodos são acessados com a **notação de ponto**, a mesma dos módulos: `meu_cachorro.name`, `meu_cachorro.sit()`.

## Como experimentar

O arquivo só define a classe e não cria nenhum cachorro, então rodá-lo não mostra nada. Para ver a classe funcionando, acrescente no fim:

```python
meu_cachorro = Dog('rex', 3)
print(meu_cachorro.age)
meu_cachorro.sit()
meu_cachorro.roll_over()
```
