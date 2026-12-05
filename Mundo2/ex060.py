# Desafio 060
# Faça um programa que leia um número qualquer e mostre o seu fatorial.

numero = int(input('Digite um numero: '))

c = numero
fatorial = 1

while c > 0:
    print(f'{c} ', end='')
    print(' x ' if c > 1 else ' = ', end='')
    fatorial *= c
    c -= 1

print(fatorial)

# Outra forma:
from math import factorial

n = int(input('Digite um numero para calcular seu fatorial: '))
f = factorial(n)
print(f)
