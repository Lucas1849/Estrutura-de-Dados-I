class Node:
    def __init__(self, newItem, nextNode):
        self.item = newItem
        self.next = nextNode

class MyLinkedList:
    def __init__(self):
        self.inicio = None
        self.final = None
        self.count = 0

    def AddFirst(self, item):

        if self.count == 0:
            newNode = Node(item,None)
            self.inicio = newNode
            self.final = newNode
        else:
            newNode = Node(item, self.inicio)
            self.inicio = newNode

        self.count += 1

    def AddLast(self, item):

        newNode = Node(item, None)

        if self.final == None:
            self.inico = newNode
        else:
            self.final.next = newNode

        self.final = newNode
        self.count += 1

    def InsertAt(self, item, pos):
        if (pos < 0 or pos > self.count):
            raise Exception("Posição Inválida")

        if pos == 0:
            self.AddFirst(item)
        elif pos == (self.count - 1):
            self.AddLast(item)
        else:
            newNode = Node(item, None)
            aux = self.inicio
            anterior = aux
            for i in range(0, pos):
                anterior = aux
                aux = aux.next

            newNode.next = aux
            anterior.next = newNode
            self.count +=1

    def RemoveFirst(self):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        if self.count == 1:
            self.inicio = None
            self.final = None
        else:
            self.inicio = self.inicio.next

        self.count -= 1

    def RemoveLast(self):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        if self.count == 1:
            self.inicio = None
            self.final = None
        else:
            aux = self.inicio
            for i in range(0, self.count -1):
                aux = aux.next

            aux.next = None
            self.final = aux
        self.count -= 1







    def Display(self):
        print('[',end='')
        aux = self.inicio
        for i in range(0,self.count):
            print(f'{aux.item} --> ',end='')
            aux = aux.next
        print(f'None]')

    def IsEmpty(self):
        return self.count == 0

ligada = MyLinkedList()
ligada.AddFirst(1)
ligada.AddFirst(2)
ligada.InsertAt(10,1)
ligada.InsertAt(72,1)
ligada.RemoveFirst()
ligada.Display()
ligada.RemoveLast()
ligada.Display()