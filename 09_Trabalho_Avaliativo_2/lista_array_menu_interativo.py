#Lucas Vieira Alves Nominato Santos
#12421GIN008

import array
from time import sleep

class MyArrayList:
    def __init__(self,s):
        self.items = array.array('i', [0 for i in range(s)])
        self.count = 0

    def AddFirst(self, newItem):
        if self.IsFull():
            raise Exception("Lista cheia")

        for i in range(self.count, 0, -1):
            self.items[i] = self.items[i-1]
        self.items[0] = newItem
        self.count += 1

    def AddLast(self, newItem):
        if self.IsFull():
            raise Exception("Lista cheia")

        self.items[self.count] = newItem
        self.count += 1

    def InsertAt(self,i,newItem):
        if self.IsFull():
            raise Exception("Lista cheia")

        if i == self.count:
            self.items[self.count] = newItem
            self.count += 1
        else:
            for e in range(self.count, i , -1):
                self.items[e] = self.items[e-1]

            self.items[i] = newItem
            self.count += 1

    def RemoveFirst(self):
        if self.count == 0:
            raise Exception('Lista Vazia')

        for i in range(0, self.count-1):
            self.items[i] = self.items[i+1]
        self.count -= 1

    def RemoveLast(self):
        if self.count == 0:
            raise Exception('Lista Vazia')

        self.count -= 1

    def Remove(self, item):
        if self.count == 0:
            raise Exception("Lista Vazia")

        k = 0
        while (k <= self.count and self.items[k] != item):
            k += 1

        if k > self.count:
            print("Item não encontrado")
        else:
            for i in range(k, self.count):
                self.items[k] = self.items[k+1]
            self.count -= 1

    def RemoveAt(self,i):
        if self.count == 0:
            raise Exception("Lista Vazia")

        if i > self.count:
            raise Exception("Posição sem variável ou inexistente")
        else:
            if i == self.count:
                self.count -= 1
            else:
                for e in range(i, self.count-1):
                    self.items[e] = self.items[e+1]
                self.count -= 1

    def Get(self, i):
        if i > self.count:
            raise Exception("Posição Inválida")

        return self.items[i]

    def Set(self,i , newItem):
        if i > self.count:
            raise Exception("Posição Inválida")

        self.items[i] = newItem

    def Find(self, item):
        try:
            for i in range(0, self.count+1):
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

        if self.count == 0:
            self.items[self.count] = item
        else:
            for i in range(0,self.count):
                if self.items[i] >= item:
                    for pos in range(self.count, i, -1):
                        self.items[pos] = self.items[pos-1]
                    self.items[i] = item
                    break
            if self.Find(item) == -1:
                self.items[self.count] = item
        self.count += 1

    def IsFull(self):
        return len(self.items) == self.count

#A quantidade de elementos da Array é manual diretamente no código, pois não foi exigido no exercício fazer de outra forma
minhaArray = MyArrayList(3)
opcao = 0
while opcao != 9:
    print(f'{"Menu de Opções":=^60}')
    print(f'[1] - Adicionar elemento no inicio')
    print(f'[2] - Adicionar elemento no final')
    print(f'[3] - Adicionar elemento ordenadamente')
    print()
    print(f'[4] - Remover elemento no inicio')
    print(f'[5] - Remover elemento no final')
    print(f'[6] - Remover elemento de uma dada posicao')
    print()
    print(f'[7] - Consultar um dado elemento esta na lista')
    print(f'[8] - Mostrar a lista')
    print(f'[9] - Encerrar')
    print()

    opcao = int(input("Informe a opcao desejada: "))
    match opcao:
        case 1:
            numb1 = int(input("Elemento: "))
            minhaArray.AddFirst(numb1)
        case 2:
            numb2 = int(input("Elemento: "))
            minhaArray.AddLast(numb2)
        case 3:
            numb3 = int(input("Elemento: "))
            minhaArray.AddSorte(numb3)
        case 4:
            minhaArray.RemoveFirst()
        case 5:
            minhaArray.RemoveLast()
        case 6:
            pos = int(input("Posição para remover: "))
            minhaArray.RemoveAt(pos)
        case 7:
            elemento = int(input("Elemento para ser encontrado: "))
            print(minhaArray.Find(elemento))
            #Utilizado para melhorar a experiência de visualização
            sleep(5)
        case 8:
            minhaArray.Display()
            #Utilizado para melhorar a experiência de visualização
            sleep(5)
        case 9:
            print(f'Encerrando....')


