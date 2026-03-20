#Lucas Vieira Alves Nominato Santos
#12421GIN008
from time import sleep
class Node:
    def __init__(self,newItem,nextNode):
        self.item = newItem
        self.next = nextNode

class CircularLinkedList:
    def __init__(self):
        self.final = None
        self.count = 0
        self.agora = None #atributo criado para armazenar o próximo nó durante a remoção

    def AddFirst(self, item):
        newNode = Node(item, None)

        if self.IsEmpty():
            newNode.next = newNode
            self.final = newNode
        else:
            newNode.next = self.final.next
            self.final.next = newNode

        self.count += 1

    def AddLast(self, item):

        self.AddFirst(item)
        self.final = self.final.next
        #Como utilizamos AddFirst o self.count += 1 ja está implementado

    def InsertAt(self, item, posic):
        newNode = Node(item, None)
        aux = self.final
        anterior = None
        for e in range(0, posic+1):
            anterior = aux
            aux = aux.next

        newNode.next = anterior.next
        anterior.next = newNode
        self.count += 1


    def RemoveFirst(self):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        if self.count >= 2:
            self.final.next = self.final.next.next
        else:
            self.final = None

        self.count -=1

    def RemoveLast(self):
        if self.IsEmpty():
            raise Exception("Lista Vazia")
        if self.count == 1:
            self.final = None
        else:
            aux = self.final
            for i in range(0, self.count-2):
                aux = aux.next

            aux.next = self.final.next
            self.final = aux

        self.count -= 1

    def Remove(self, item):
        if self.IsEmpty():
            raise Exception("Lista Cheia")

        aux = self.final.next
        anterior = self.final
        while (aux != item and aux != self.final):
            anterior = aux
            aux = aux.next

        if (aux.item != item):
            return False
        if (aux == aux.next):
            self.final = None
        else:
            anterior.next = aux.next
            if (aux == self.final):
                self.final = anterior

        self.count -= 1
        return True

    def Find(self, item):
        if self.IsEmpty():
            raise Exception("Lista vazia")

        pos = 0
        aux = self.final
        while (pos < self.count):
            if aux.item == item:
                return 1
            aux = aux.next
            pos += 1
        return -1

    def Display(self):
        print("[",end='')
        aux = self.final
        for i in range(0,self.count):
            print(f'{aux.item} --> ',end='')
            aux = aux.next

        print(f'{self.final.item}]')

    def Get(self, i):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        if i > self.count:
            raise Exception("Posição Inválida")

        aux = self.final
        for i in range(0,i+1):
            aux = aux.next
        print(aux.item)

    def Set(self, item, pos):
        if self.IsEmpty():
            raise Exception("Lista Vazia")
        if pos > self.count:
            raise Exception("Posição Inválida")

        aux = self.final
        for i in range(0,pos+1):
            aux = aux.next

        aux.item = item

    def IsEmpty(self):
        return self.final == None

    def __CountNodesAndRemove(self, m):
        if self.IsEmpty():
            raise Exception('Lista Vazia')

        if self.agora == None:
            self.agora = self.final.next

        aux = self.agora
        anterior = aux
        for i in range(0, m - 1):
            anterior = aux
            aux = aux.next

        self.agora = aux.next
        anterior.next = self.agora

        if aux == self.final:
            self.final = anterior

        self.count -= 1

    def Josephus(self, m):
        self.agora = None
        items = self.count
        for i in range(0, items - 1):
            self.__CountNodesAndRemove(m)

        return self.Display()


circular = CircularLinkedList()
print(f'{"Problema de Josephus":=^60}')
quantidade = (int(input("Quantas pessoas estão no círculo (N) ? ")))
for i in range(quantidade):
    circular.AddLast(int(input(f'Número da {i+1}ª pessoa: ')))
contagem = int(input(f'Como você irá orientar sua contagem (M) ? '))
print(f'{"Círculo com todas as pessoas vivas":=^60}')
circular.Display()
print('Execuções ocorrendo...')
sleep(5)
print(f'{"Sobrevivente":=^60}')
circular.Josephus(contagem)
