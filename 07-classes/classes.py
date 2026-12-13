class Dog:

    def __init__(self, name, age):
        """Inicializa os atributos name e age."""
        self.name = name
        self.age = age
    
    def sit(self):
        """simula um cachorro sentado e respondendo a um comando"""
        print(f'{self.name.title()} is now sitting.')

    def roll_over(self):
        """simula um cachorro rolando em resposta a um comando"""
        print(f'{self.name.title()} rolled over!')


