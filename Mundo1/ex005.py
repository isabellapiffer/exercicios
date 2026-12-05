# Exercício 005
# Leia um número e mostre a tabuada completa dele (de 1 a 10).
# NÍVEL: Intermediário

numero = int(input('Digite um numero para ver sua tabuada completa: '))

for n in range(1, 11):
    #  print(numero, 'x', n, '=', numero * n)
    print('{} x {:2} = {}'.format(numero, n, numero * n))
