# Desafio 063
# Escreva um programa que leia um número N inteiro qualquer e mostre na tela
# os N primeiros elementos de uma sequência de Fibonacci.

numero = int(input('Digite um numero: '))

termoUm = 0
termoDois = 1

contador = 0

while contador < numero:
    print(f'{termoUm} -> ', end='')
    proximoTermo = termoUm + termoDois
    termoUm = termoDois
    termoDois = proximoTermo
    contador += 1
print('FIM')
