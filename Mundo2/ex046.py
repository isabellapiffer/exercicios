# Desafio 046
# Faça um programa que mostre na tela uma contagem regressiva para o estouro
# dos fogos de artifício, indo de 10 até 0, com uma pausa de 1 segundo entre eles.

import time

inicio = 10
pausa = 1
fim = -1

for contador in range(inicio, fim, -1):
    print(contador)
    time.sleep(pausa)
print('FELIZ ANO NOVO')
