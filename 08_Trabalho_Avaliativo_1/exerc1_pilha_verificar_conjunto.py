# Lucas Vieira Alves Nominato Santos
# 12421GIN008
class Pilha:
    def __init__(self):
        self.dados = []

    def __len__(self):
        return len(self.dados)

    def desempilha(self):
        return self.dados.pop()

    def empilha(self, dado):
        self.dados.append(dado)

    def vazia(self):
        return self.dados == []

    def topo(self):
        return self.dados[-1]
def verificar(palavra):
    pilhaInicio = Pilha()
    pilhaFinal = Pilha()
    tamanho = len(palavra)
    meio = tamanho//2
    for i in range(0,len(palavra)):
        if palavra[i] in 'abc' and (tamanho%2 != 0 and palavra[meio] == 'c'):
            if palavra[i] == palavra[meio]:
                continue
            if i < meio:
                pilhaInicio.empilha(palavra[i])
            else:
                pilhaFinal.empilha(palavra[i])
        else:
            return f'Não pertence ao conjunto'

    if pilhaInicio.__len__() == pilhaFinal.__len__():
        palavraIn = ''
        palavraFi = ''
        conjunto = ''
        for c in range(pilhaFinal.__len__()):
            palavraIn += pilhaFinal .desempilha()
            palavraFi += pilhaInicio.desempilha()
        conjunto = palavraIn+'c'+palavraFi
        if palavra == conjunto:
            return 'Pertence ao conjunto'
        else:
            return 'Não pertence ao conjunto'


print(verificar("bbacabb"))
print(verificar("abba"))
