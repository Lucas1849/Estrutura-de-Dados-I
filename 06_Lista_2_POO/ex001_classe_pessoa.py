class Pessoa:

    def __init__(self, nome1, id1, end1):
        self.nome = nome1
        self.id = id1
        self.end = end1

    def getend(self):
        return self.end

    def setEndereco(self,endereco):
        self.end = endereco

p = Pessoa("Lucas",18,"Avenida Manuel Lúcio 520")
print(p.getend())
p.setEndereco("Rua Sebastião Rangel 870")
print(p.getend())
