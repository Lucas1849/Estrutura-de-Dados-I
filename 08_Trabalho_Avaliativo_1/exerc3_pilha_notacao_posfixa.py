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

    def topo(self):
        return self.dados[-1]

    def vazia(self):
        return self.dados == []

def expressposfixa(polonesa):
    pilhaNumb = Pilha()
    caracteres = polonesa.split(' ')
    for i in range(len(caracteres)):
        if caracteres[i].isnumeric():
            pilhaNumb.empilha(float(caracteres[i]))
        else:
            numb2 = pilhaNumb.desempilha()
            numb1 = pilhaNumb.desempilha()
            match caracteres[i]:
                case '+':
                    pilhaNumb.empilha(numb1+numb2)
                case '-':
                    pilhaNumb.empilha(numb1-numb2)
                case '*':
                    pilhaNumb.empilha(numb1*numb2)
                case '/':
                    pilhaNumb.empilha(numb1/numb2)
    return pilhaNumb.desempilha()

print(expressposfixa('3 4 -'))