class Node:
    def __init__(self, newItem, nextNode):
        self.item = newItem
        self.next = nextNode

class MyLinkedList:
    def __init__(self):
        self.inicio = None
        self.final = None
        self.count = 0

    def AddFirst(self,newItem):
        newNode = Node(newItem, None)

        newNode.next = self.inicio

        self.inicio = newNode

        if (self.final == None):
            self.final = newNode
        self.count += 1

    def AddLast(self,newItem):
        newNode = Node(newItem, None)

        if (self.final == None):
            self.inicio = newNode
        else:
            self.final.next = newNode

        self.final = newNode
        self.count += 1

    def InsertAt(self,p,newItem):
        if (p < 0 or p > self.count):
            raise Exception("Posição Inexistente")
        newNode = Node(newItem, None)

        if (p==0):
            newNode.next = self.inicio
            self.inicio = newNode
        else:
            aux = self.inicio
            for i in range(0,p-1):
                aux = aux.next
            newNode.next = aux.next
            aux.next = newNode

        if (p == self.count):
            self.final = newNode
        self.count += 1

    def RemoveFirst(self):
        if (self.IsEmpty()):
            raise Exception("Lista vazia")
        self.inicio = self.inicio.next

        if (self.inicio == None):
            self.final = None
        self.count -= 1

    def RemoveLast(self):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        if self.count == 1:
            self.inicio = None
            self.final = None
        else:
            aux = self.inicio
            for i in range(0, self.count -2):
                aux = aux.next
            aux.next = None
            self.final = aux
        self.count -= 1

    def Remove(self, item):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        aux = self.inicio
        anterior = None
        while (aux != None and aux.item != item):
            anterior = aux
            aux = aux.next

        if (aux == None):
            return False
        if (aux == self.inicio):
            self.inicio = aux.next
        else:
            anterior.next = aux.next

        if (aux == self.final):
            self.final = anterior
        self.count -= 1
        return True

    def RemoveAt(self, p):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        if p < 0 or p >= self.count:
            raise Exception("Posição Inválida")

        if p == 0:

            self.inicio = self.inicio.next

            if self.inicio == None:
                self.final = None
            else:
                aux = self.inicio

                for i in range(0, p - 1):
                    aux = aux.next

                aux.next = aux.next.next
                if aux.next == None:
                    self.final = aux

        self.count -= 1

    def Display(self):
        print('[',end='')
        aux = self.inicio
        for i in range(0,self.count):
            print(f'{aux.item} --> ',end='')
            aux = aux.next
        print('None ]')

    def Find(self, item):
        aux = self.inicio

        while aux != None:
            if aux.item == item:
                return 1
            aux = aux.next

        return -1

    def Get(self, i):
        aux = self.inicio
        if i < 0 or i >= self.count:
            raise Exception("Posição inválida")
        else:
            for j in range(0, i):
                aux = aux.next

        print(aux.item)

    def Set(self,pos,item):
        if self.IsEmpty():
            raise Exception("Lista Vazia")
        if pos < 0 or pos >= self.count:
            raise Exception("Posição Inválida")

        aux = self.inicio
        for i in range(0, pos):
            aux = aux.next

        aux.item = item

    def AddSorted(self, item):
        aux = self.inicio
        anterior = None

        while (aux != None and aux.item < item):
            anterior = aux
            aux = aux.next

        newNode = Node(item, aux)

        if anterior == None:
            self.inicio = newNode
            if self.final == None:
                self.final = newNode
        else:
            anterior.next = newNode
            if aux == None:
                self.final = newNode

        self.count += 1

    def IsEmpty(self):
        return self.inicio == None
