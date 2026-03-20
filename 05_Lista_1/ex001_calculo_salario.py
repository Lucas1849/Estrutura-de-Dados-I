# Faça um programa que leia o valor da hora de trabalho (em reais) e o número de horas trabalhadas no
#mês. Imprima o valor a ser pago ao funcionário, adicionando 10% sobre o valor calculado.

horatrabalho = float(input(f'Digite o valor da sua hora de trabalho: '))
horastrabalhadas = float(input(f'Quantas horas você trabalhou: '))
print(f'Você receberá R${(horatrabalho*horastrabalhadas)*1.1}')