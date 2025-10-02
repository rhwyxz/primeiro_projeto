class Carro:
    def __init__(self, modelo, ano):
        self.ano = ano
        self.modelo = modelo
        self.velocidade = 0
    def acelerar(self):
        print("acelerar o modelo: ", self.modelo, self.ano)
    def frear(self):
        print("frear")
    def acenderfarol(self):
        print("acender farol")          

polo = Carro("polo", 1992)
polo.acelerar()
duster = Carro("duster", 2000)
duster.acelerar()