# Exercício 032
# Faça um programa que leia três números e mostre qual é o maior e qual é o menor.
# NÍVEL: Difícil

numero1 = int(input('Digite o primeiro numero: '))
numero2 = int(input('Digite o segundo numero: '))
numero3 = int(input('Digite o terceiro numero: '))

if numero1 > numero2:
    maior = numero1
    menor = numero2
else:
    maior = numero2
    menor = numero1

if numero3 > maior:
    maior = numero3
if numero3 < menor:
    menor = numero3

print('O maior numero é o {}'.format(maior))
print('O menor numero é o {}'.format(menor))
