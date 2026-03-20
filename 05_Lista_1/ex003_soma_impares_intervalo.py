inicio, final = map(int, input(f'Digite o valor inicial e valor final: ').split())
soma = 0
for n in range(inicio, final+1):
    if n%2 == 0:
        continue
    else:
        soma += n
print(f'Soma dos ímpares neste intervalo: {soma}')