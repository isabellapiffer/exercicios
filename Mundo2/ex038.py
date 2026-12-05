# Desafio 038
# Escreva um programa que leia dois números inteiros e compare-os, mostrando
# na tela uma mensagem:
# - O primeiro valor é maior
# - O segundo valor é maior
# - Não existe valor maior, os dois são iguais

numeroUm = int(input('Digite o primeiro numero: '))
numeroDois = int(input('Digite o segundo numero: '))

if numeroUm > numeroDois:
    print(f'O {numeroUm} é maior que {numeroDois}')
elif numeroUm < numeroDois:
    print(f'O {numeroDois} é maior que {numeroUm}')
elif numeroUm == numeroDois:
    print(f'Os numeros são iguais')
