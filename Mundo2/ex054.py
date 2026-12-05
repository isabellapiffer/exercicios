# Desafio 054
# Crie um programa que leia o ano de nascimento de sete pessoas. No final,
# mostre quantas pessoas ainda não atingiram a maioridade e quantas já são maiores.

from datetime import date

atual = date.today().year
maior = 0
menor = 0

for c in range(0, 7):
    ano = int(input('Que ano você nasceu? '))
    idade = atual - ano
    if idade >= 18:
        maior += 1
    else:
        menor += 1
print(f'{maior} são maiores de idade')
print(f'{menor} são menores de idade')
