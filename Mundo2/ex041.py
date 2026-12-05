# Desafio 041
# A Confederação Nacional de Natação precisa de um programa que leia o ano de
# nascimento de um atleta e mostre sua categoria, de acordo com a idade:
# - Até 9 anos: MIRIM
# - Até 14 anos: INFANTIL
# - Até 19 anos: JÚNIOR
# - Até 25 anos: SÊNIOR
# - Acima: MASTER

from datetime import date

dataAtual = date.today().year
anoDeNascimento = int(input('Digite seu ano de nascimento: '))
idade = dataAtual - anoDeNascimento
print(idade)

if idade > 25:
    print('Você é master!')
elif idade >= 20:
    print('Você é senior!')
elif 15 <= idade <= 19:
    print('Você é junior')
elif 10 <= idade <= 14:
    print('Você é infantil')
else:
    print('Você é mirim!')
