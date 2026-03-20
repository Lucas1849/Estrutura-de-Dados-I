class Pilha:
    def __init__(self):
        self.dados = []

    def __len__(self):
        return len(self.dados)

    def vazia(self):
        return self.dados == []

    def empilha(self,item):
        self.dados.append(item)

    def desempilha(self):
        return self.dados.pop()

    def topo(self):
        return self.dados[-1]

def sortear(pilha):
    for l in range(pilha.__len__()):
        for k in range(pilha.__len__()-1):
            if pilha.dados[l] < pilha.dados[k]:
                pilha.dados[k],pilha.dados[l] = pilha.dados[l],pilha.dados[k]


pilha1 = Pilha()
pilha1.empilha(4)
pilha1.empilha(7)
pilha1.empilha(9)
pilha1.empilha(3)
pilha1.empilha(7)
pilha1.empilha(8)

print(pilha1.dados)
sortear(pilha1)
print(pilha1.dados)