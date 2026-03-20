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

fila1 = Fila()
for i in range(5):
    fila1.inserir(int(input()))

print(fila1.elemento)
def somentepositivo(fila):
    filaresultado = Fila()
    for i in range(fila.tamanho()):
        aux = fila.remove()
        if aux >= 0:
            filaresultado.inserir(aux)
        else:
            continue
    return filaresultado.elemento

print(somentepositivo(fila1))
