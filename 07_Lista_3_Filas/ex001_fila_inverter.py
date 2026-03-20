from collections import deque

class Fila:
    def __init__(self):
        self.elemento = deque()

    def inserir(self,item):
        self.elemento.append(item)

    def remove(self):
        return self.elemento.popleft()

    def vazia(self):
        return not bool(self.elemento)

    def inverso(self):
        self.elemento.reverse()

    def tamanho(self):
        return len(self.elemento)

quant = int(input('Quantos elementos vão ter a fila ? '))
fila1 = Fila()
for i in range(quant):
    fila1.inserir(int(input()))

def inverter(fila):
    tamanho = fila.tamanho()
    fila2 = Fila()
    fila1.inverso()
    for i in range(tamanho):
        fila2.inserir(fila1.remove())
    return fila2.elemento

print(inverter(fila1))
