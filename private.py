class Funcionario:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.__cpf = cpf #atributo privado

    def exibir_dados(self):
        print(f"Nome: {self.nome},CPF:{self._cpf}")#acesso inteiro funciona

f = Funcionario("Carlos", "123.456.789-00")
#print(f._cpf)#isso dara um erro!atribbuteerror

#jeito de burlar(nao façã isso. é so para entender como funcina):
print(f._Funcionario_cpf)