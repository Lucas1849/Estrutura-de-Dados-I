import array

class ListaArray:
    def __init__(self,s):
        self.dados = array.array('i', [0 for i in range(s)])
        self.count = 0

    def AddFirst(self, item):
        if self.IsFull():
            raise Exception("Lista cheia")

        for i in range(self.count, 0, -1):
            self.dados[i] = self.dados[i - 1]

        self.dados[0] = item
        self.count += 1

    def AddLast(self, item):
        if self.IsFull():
            raise Exception("Lista cheia")

        self.dados[self.count] = item
        self.count += 1

    def InsertAt(self,i, item):
        if self.IsFull():
            raise Exception("Lista cheia")

        if i < 0 or i > self.count:
            raise Exception("Posição inválida")

        for j in range(self.count, i, -1):
            self.dados[j] = self.dados[j - 1]
        self.dados[i] = item
        self.count += 1

    def RemoveFirst(self):
        if self.count == 0:
            raise Exception('Lista vazia')

        for i in range(0, self.count-1):
            self.dados[i] = self.dados[i + 1]

        self.count -= 1

    def RemoveLast(self):
        if self.count == 0:
            raise Exception('Lista vazia')

        self.count -= 1

    def Remove(self, item):
        if self.count == 0:
            raise Exception("Lista vazia")

        k = 0
        while (k <= self.count and self.dados[k] != item):
            k += 1

        if k < self.count:
            for i in range(k, self.count - 1):
                self.dados[i] = self.dados[i + 1]
        self.count -= 1

    def RemoveAt(self,i):
        if self.count == 0:
            raise Exception("Lista Vazia")

        if i < 0 or i >= self.count:
            raise Exception("Posição inválida")

        for i in range(i, self.count - 1):
            self.dados[i] = self.dados[i + 1]
        self.count -= 1

    def Get(self, i):
        if i > self.count:
            raise Exception("Posição não existe")

        return self.dados[i]

    def Set(self,i , newItem):
        if i < 0 or i >= self.count:
            raise Exception("Posição Inválida")

        self.dados[i] = newItem

    def Find(self, item):
        for i in range(self.count):
            if self.dados[i] == item:
                return 1
        return -1

    def Display(self):
        print(self.dados[0:self.count])

    def AddSorte(self, item):
        if self.IsFull():
            raise Exception("Lista Cheia")
        pos = 0
        while pos < self.count and self.dados[pos] < item:
            pos += 1
        self.InsertAt(pos, item)

    def IsFull(self):
        return len(self.dados) == self.count


lista = ListaArray(6)
lista.AddLast(20) # => [20]
lista.Display()
lista.AddLast(30) # => [20, 30]
lista.Display()
lista.AddFirst(10) # => [10, 20, 30]
lista.Display()
lista.InsertAt(1,15) # => [10, 15, 20, 30]
lista.Display()
lista.InsertAt(3,25) # => [10, 15, 20, 25, 30]
lista.Display()
lista.RemoveFirst() # => [15, 20, 25, 30]
lista.Display()
lista.Remove(25) # => [15, 20, 30]
lista.Display()
lista.RemoveAt(1) # => [15, 30]
lista.Display()
print(lista.Get(0)) # retorna o 15, sem remover
lista.Set(1, 35) # => [15, 35]
lista.Display()