from collections import deque

class Fila:
    def __init__(self):
        self.elemento = deque()

    def inserir(self,item):
        self.elemento.append(item)

    def remover(self):
        return self.elemento.popleft()

    def tamanho(self):
        return len(self.elemento)

    def vazia(self):
        return not bool(self.elemento)

    def inverso(self):
        return self.elemento.reverse()

def concat(fila1, fila2):
    fila3 = Fila()
    while not fila1.vazia() or not fila2.vazia():
        if fila1.tamanho():
            fila3.inserir(fila1.remover())
        if fila2.tamanho():
            fila3.inserir(fila2.remover())
    return fila3.elemento

fila1 = Fila()
fila1.inserir(1)
fila1.inserir(2)
fila1.inserir(5)
fila2 = Fila()
fila2.inserir(1)
fila2.inserir(3)
fila2.inserir(7)
fila2.inserir(10)
fila2.inserir(12)
print(concat(fila1,fila2))
