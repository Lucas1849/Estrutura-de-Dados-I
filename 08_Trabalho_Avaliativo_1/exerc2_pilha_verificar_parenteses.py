# Lucas Vieira Alves Nominato Santos
# 12421GIN008
class Pilha:
    def __init__(self):
        self.dados = []

    def __len__(self):
        return len(self.dados)

    def empilha(self,item):
        self.dados.append(item)

    def desempilha(self):
        return self.dados.pop()

    def vazio(self):
        return self.dados == []

    def topo(self):
        return self.dados[-1]

def verificarExpress(expr):
    pilha1 = Pilha()
    for i in range(0,len(expr)):
        if expr[i] == "(":
            pilha1.empilha(expr[i])
        elif expr[i] == ")":
            if pilha1.__len__() != 0:
                pilha1.desempilha()
            else:
                pilha1.empilha(")")

    if pilha1.__len__() == 0:
        return f'Correto'
    else:
        return f'Incorreto'

print(verificarExpress("(())-(()())-()()"))
print(verificarExpress(")(-(()(-))(("))
