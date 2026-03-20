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

def contarimpar(fila):
    tamanho = fila.tamanho()
    count = 0
    for _ in range(tamanho):
        elemento = fila.remover()
        if elemento % 2 == 0 or elemento == 1:
            continue
        else:
            count += 1
    return f'{count} números ímpares'

fila1 = Fila()
n = int(input('Quantas elementos a fila terá? '))
for i in range(n):
    fila1.inserir(int(input("Digite elemento: ")))
print(contarimpar(fila1))
