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


pilha1 = Pilha()
pilha1.empilha(3)
pilha1.empilha(7)
pilha1.empilha(8)
print(pilha1.dados)
pilha1.desempilha()
pilha1.desempilha()
pilha1.empilha(10)
print(pilha1.dados)
pilha1.empilha(4)
pilha1.empilha(7)
pilha1.empilha(9)
print(pilha1.dados)

#Exercicio2
def sortepilha(pilha):
    pilhaAux = Pilha()
    while pilha.vazia() == False:
        temp = pilha.desempilha()
        while pilhaAux.vazia() == False and pilhaAux.topo() < temp:
            pilha.empilha(pilhaAux.desempilha())

        pilhaAux.empilha(temp)
    while pilhaAux.vazia() == False:
        pilha.empilha(pilhaAux.desempilha())

    return pilha.dados

#Exercicio3
print(pilha1.dados)
maior = pilha1.topo()
menor = pilha1.topo()
soma = 0
tamanho = pilha1.__len__()
for j in range(tamanho-1, -1, -1):
    if pilha1.dados[j] > maior:
        maior = pilha1.dados[j]
    if pilha1.dados[j] < menor:
        menor = pilha1.dados[j]
    soma += pilha1.dados[j]
    pilha1.desempilha()

pilha1.empilha(3)
pilha1.empilha(7)
pilha1.empilha(8)
pilha1.empilha(4)
pilha1.empilha(7)
pilha1.empilha(9)
print(f'O maior valor da pilha é {maior}')
print(f'O menor valor da pilha é {menor}')
print(f'A média dos valores é {soma/tamanho}')
print(pilha1.dados)
print(sortepilha(pilha1))