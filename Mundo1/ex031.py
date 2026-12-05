# Exercício 031
# Faça um programa que leia um ano qualquer e mostre se ele é bissexto.
# NÍVEL: Difícil

from datetime import date

ano = int(input('Digite o ano: '))

bissexto = (ano % 4 == 0 and ano % 100 != 0) or ano % 400 == 0

if ano == 0:
    ano = date.today().year
if bissexto:
    print('O ano é bissexto', format(ano))
else:
    print('Ano não é bissexto'.format(ano))
