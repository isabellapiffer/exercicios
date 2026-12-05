# Desafio 055
# Faça um programa que leia o peso de cinco pessoas. No final, mostre qual foi
# o maior e o menor peso lidos.

maiorPeso = 0
menorPeso = 0

for c in range(0, 5):
    peso = float(input('Digite seu peso: '))
    if c == 0:
        maiorPeso = peso
        menorPeso = peso
    else:
        if peso > maiorPeso:
            maiorPeso = peso
        if peso < menorPeso:
            menorPeso = peso
print(f'O maior peso lido foi de {maiorPeso}kg')
print(f'O menor peso lido foi de {menorPeso}kg')
