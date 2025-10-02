class Bicicleta:
    def __init__(self, modelo, cor, aro):
        self.modelo = modelo
        self.cor = cor
        self.aro = aro
    def pedalar(self):
        print("o modelo, cor e aro da bibicleta é: ", self.modelo, self.cor, self.aro)
        

krw = Bicicleta("KRW", "verde", 29)
krw.pedalar()
streetgo = Bicicleta("Street Go", "amarela", 26)
streetgo.pedalar()
alfameq = Bicicleta("Alfameq", "preta", 21)
alfameq.pedalar()