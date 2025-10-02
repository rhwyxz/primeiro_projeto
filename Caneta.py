class Caneta:
    def __init__(self, modelo, cor):
        self.modelo = modelo
        self.cor = cor
    def escrever(self):
        print("o modelo e cor da caneta é: ", self.modelo, self.cor)
        
bic = Caneta("bic", "preta")
bic.escrever()
fabercastell = Caneta("Faber Castell", "azul")
fabercastell.escrever()