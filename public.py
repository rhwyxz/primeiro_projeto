class Pessoa:
    def __init__(self, nome):
        self.nome = nome #atributo publico

p = Pessoa("Ana")
print(p.nome)
p.nome = 'Ana Silva'
print(p.nome)

