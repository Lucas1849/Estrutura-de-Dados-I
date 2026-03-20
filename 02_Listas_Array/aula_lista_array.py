import array
class MyArrayList:
    def __init__(self,s ):
        self.items = array.array('i', [0 for i in range(s)])
        self.count = 0


    def AddLast(self, newItem):
        if self.IsFull():
            raise Exception("lista cheia")

        self.items[self.count] = newItem
        self.count += 1

    def AddFirst(self, newItem):
        if self.IsFull():
            raise Exception("lista cheia")

        for i in range(self.count, 0, -1):
            self.items[i] = self.items[i - 1]

        self.items[0] = newItem
        self.count += 1

    def InsertAt(self, i, newItem):
        if lista.IsFull():
            raise Exception("Não possui essa posição")

        for e in range(self.count, i, -1):
            self.items[e] = self.items[e - 1]
        self.items[i] = newItem
        self.count += 1


    def RemoveLast(self):
        if self.IsEmpty():
            raise Exception("lista vazia")
        self.count -= 1

    def RemoveFirst(self):
        if self.IsEmpty():
            raise Exception("lista vazia")

        for i in range(0,self.count - 1):
            self.items[i] = self.items[i+1]

        self.count -= 1

    def Remove(self, item):
        k = 0
        while (k < self.count and self.items[k] != item):
            k += 1

        if k < self.count:
            for i in range(k, self.count -1 ):
                self.items[i] = self.items[i + 1]
            self.count -= 1
            return True
        return False

    def RemoveAt(self, i):
        if i >= self.count:
            raise Exception("Pos. Inválida")

        for e in range(i, self.count):
            self.items[e] = self.items[e + 1]

        self.count -= 1

    def Find(self, Item):
        for i in range(0,self.count):
            if self.items[i] == Item:
                return True
        return False

    def Get(self, i):
        if (i >= self.count):
            raise Exception("Pos. Inválida")
        return self.items[i]

    def Set(self,i, newItem):
        if (i >= self.count):
            raise Exception("Pos Inválida")
        self.items[i] = newItem

    def IsEmpty(self):
        return (self.count == 0)

    def IsFull(self):
        return self.count == len(self.items)

    def Count(self):
        return self.count

    def AddSorted(self, item):
        k = 0
        while (k < self.count and self.items[k] <= item):
            k += 1

        for i in range(self.count, k , -1):
            self.items[i] = self.items[i -1]

        self.items[k] = item
        self.count += 1

    def Display(self):
        return self.items


lista = MyArrayList(4)
lista.AddLast(2)
lista.AddLast(3)
lista.AddLast(4)

print(lista.Find(4))
print(lista.Display())
lista.InsertAt(2,8)
print(lista.Display())

