dia, mes, ano = map(int,input(f'Data de nascimento(xx/x/xxxx): ').split('/'))
anobissexto = ano%4 == 0 and ano%100 != 0 or ano%4 == 0 and ano%100 == 0 and ano%400 == 0
validade = False
mesescom31 = [1,3,5,7,8,10,12]
mesescom30 = [4,6,9,11]
if anobissexto == True:
    if 0 < mes < 13 and ano <= 2025 :
        if mes == 2 and 0 < dia <= 29:
            validade = True
        if 0 < dia <= 30 and mes in mesescom30:
            validade = True
        if 0 < dia <= 31 and mes in mesescom31:
            validade = True
else:
    if 0 < mes < 13 and ano <= 2025:
        if mes == 2 and 0 < dia <= 28:
            validade = True
        if 0 < dia <= 30 and mes in mesescom30:
            validade = True
        if 0 < dia <= 31 and mes in mesescom31:
            validade = True

if validade == True:
    print(f'Data válida')
else:
    print(f'Data inválida')
