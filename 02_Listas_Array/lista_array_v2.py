import array
class MyArraylist:
    def __init__(self, s):
        self.items = array.array('i', [0 for i in range(0, s)])
        self.count = 0

    def AddFirst(self, item):
        if self.IsFull():
            raise Exception("Lista Cheia")

        for i in range(self.count, 0, -1):
            self.items[i] = self.count[i - 1]

        self.items[0] = item
        self.count += 1

    def AddLast(self, item):
        if self.IsFull():
            raise Exception("Lista Cheia")

        self.items[self.count] = item
        self.count += 1

    def InsertAt(self, item, pos):
        if self.IsFull():
            raise Exception("Lista Cheia")

        if pos < 0 or pos > len(self.items):
            raise Exception("Posição Inválida")

        if pos == self.count:
            self.AddLast()
        else:
            for i in range(self.count, pos, -1):
                self.items[i] = self.items[i - 1]
            self.items[pos] = item
            self.count += 1

    def RemoveFirst(self):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        if self.count == 1:
            self.count -= 1
        else:
            for i in range(0, self.count - 1):
                self.items[i] = self.items[i + 1]
            self.count -= 1

    def RemoveLast(self):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        self.count -= 1

    def Remove(self, item):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        k = 0
        while (k <= self.count and self.items[k] != item):
            k += 1

        if k > self.count:
            raise Exception("Item não encontrado")
        else:
            for i in range(k, self.count - 1):
                self.items[i] = self.items[i + 1]
            self.count -= 1

    def RemoveAt(self, pos):
        if self.IsEmpty():
            raise Exception("Lista Vazia")

        if pos > self.count:
            raise Exception("Posição Inválida")
        else:
            for i in range(pos, self.count - 1):
                self.items[i] = self.items[i + 1]
            self.count -= 1

    def Get(self, pos):
        if pos > self.count:
            raise Exception("Posição Inválida")

        return self.items[pos]

    def Set(self, pos, item):
        if pos > self.count:
            raise Exception("Posição Inválida")

        self.items[pos] = item

    def Find(self, item):
        try:
            for i in range(0,self.count):
                if self.items[i] == item:
                    return 1
        except:
            return -1
        else:
            return -1

    def Display(self):
        print(self.items[0:self.count])

    def AddSorte(self, item):
        if self.IsFull():
            raise Exception("Lista Cheia")

        for i in range(0,self.count):
            if self.items[i] >= item:
                for e in range(self.count, i, -1):
                    self.items[e] = self.items[e - 1]
                self.items[i] = item

        if self.Find(item) == -1:
            self.AddLast(item)
        self.count += 1

    def IsEmpty(self):
        return self.count == 0

    def IsFull(self):
        return self.count == len(self.items)


listaArray = MyArraylist(4)
listaArray.AddFirst(2)
listaArray.AddLast(8)
listaArray.AddSorte(7)


print(listaArray.items)