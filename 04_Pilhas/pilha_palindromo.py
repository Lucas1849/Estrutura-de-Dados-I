class Pilha:
    def __init__(self):
        self.dados = []

    def __len__(self):
        return len(self.dados)

    def vazia(self):
        return self.dados == []

    def empilhe(self, item):
        self.dados.append(item)

    def desempilhe(self):
        return self.dados.pop()

    def topo(self):
        return self.dados[-1]


def testes():
    n = len(TESTE)
    for t in range(n):
        s = TESTE[t]
        r = ESPERADO[t]
        print(f'{s}: devolveu {palindromo(s)} e deve ser {r}')


def palindromo(lista):
    ''' (str) -> bool
    Verifica se a string s é palíndromo.
    Dica: use uma pilha para inverter s.
    '''
    palin = []
    p1 = Pilha()
    n = 0
    while len(lista) != len(palin):
        palavra = ''
        for c in lista[n]:
            p1.empilhe(c)
        while p1.vazia() != True:
            palavra += p1.desempilhe()
        print(palavra)
        if palavra == lista[n]:
            palin.append(True)
        else:
            palin.append(False)
        n += 1
    return palin

Teste = ['ahlip', 'ala', 'sala', 'salas', 'socorrammesubinoonibusemmarrocos']
ESPERADO = [False, True, False, True, True]
print(palindromo(Teste))
