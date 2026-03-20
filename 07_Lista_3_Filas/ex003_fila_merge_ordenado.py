from collections import deque

class Fila:
    def __init__(self):
        self.elemento = deque()

    def tamanho(self):
        return len(self.elemento)

    def inserir(self,item):
        self.elemento.append(item)

    def remove(self):
        return self.elemento.popleft()

    def vazia(self):
        return not bool(self.elemento)

    def inverso(self):
        self.elemento.reverse()

def ordenarFila(fila1,fila2,fila3):
    aux1 = fila1.remove()
    aux2 = fila2.remove()
    count1 = False
    count2 = False
    while not fila1.vazia() and not fila2.vazia():
        if aux1 < aux2:
            fila3.inserir(aux1)
            aux1 = fila1.remove()
            if fila1.tamanho() == 0:
                count1 = True
        else:
            fila3.inserir(aux2)
            aux2 = fila2.remove()
            if fila2.tamanho() == 0:
                count2 = True
    if count1 == True:
        fila3.inserir(aux1)
    if count2 == True:
        fila3.inserir(aux2)
    if not fila1.vazia():
        fila3.inserir(aux1)
        for i in range(fila1.tamanho()):
            aux1 = fila1.remove()
            fila3.inserir(aux1)
    if not fila2.vazia():
        fila3.inserir(aux2)
        for i in range(fila2.tamanho()):
            aux2 = fila2.remove()
            fila3.inserir(aux2)
    return fila3.elemento

fila1 = Fila()
fila2 = Fila()
fila3 = Fila()
quantidade1 = int(input("Quantos elementos terá a fila 1 ? "))
for i in range(quantidade1):
    fila1.inserir(int(input()))
quantidade2 = int(input("Quantos elementos terá a fila 2 ? "))
for i in range(quantidade2):
    fila2.inserir(int(input()))
print(ordenarFila(fila1,fila2,fila3))
