class Funcionario():

    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario
        self.cargo = 'Funcionario'

    def get_cargo(self):
        return self.__cargo

    def promover(self):
        self.salario *=1.10

    def exibir_informacoes(self):
        return (self.nome, self.__cargo, self.salario)


class Gerente(Funcionario):

    def __init__ (self, nome, salario, bonus):
        super().__init__(nome, salario)
        self._funcionario__cargo = 'Gerente'
        self._bonus = bonus

    def get_bonus(self):
        return self._bonus

    def set_bonus(self, novo_bonus):
        aumento = self.salario *0.15
        adicional_bonus = self.salario * (self.__bonus /100)
        self.salario *= aumento + adicional_bonus


    def set_bonus(self, novo_bonus):
        self.__bonus = novo_bonus

    def exibir_infromacoes(self):
        return [self.nome, self.__cargo, self.salario]

    # Criando um funcionário comum
    func1 = Funcionario('João Silva', 3000)
    print("--- Informações Iniciais do Funcionário ---")
    func1.exibir_informacoes()

    # Promovendo o funcionário
    print("\\n--- Promovendo o Funcionário ---")
    func1.promover()
    func1.exibir_informacoes()

    print("\\n" + "="*30 + "\\n")

    # Criando um gerente
    gerente1 = Gerente("Ana Costa", 7000, 5) # 5% de bônus
    print("--- Informações Iniciais do Gerente ---")
    gerente1.exibir_informacoes()

    # Promovendo o gerente
    print("\\n--- Promovendo o Gerente ---")
    gerente1.promover()
    gerente1.exibir_informacoes()

    # Usando o Setter para alterar o bônus
    print("\\n--- Alterando o bônus do Gerente ---")
    gerente1.set_bonus(10) # Novo bônus de 10%
    gerente1.exibir_informacoes()