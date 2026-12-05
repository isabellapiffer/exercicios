# Desafio 039
# Faça um programa que leia o ano de nascimento de um jovem e informe, de
# acordo com a sua idade, se ele ainda vai se alistar ao serviço militar, se é
# a hora de se alistar ou se já passou do tempo do alistamento. O programa
# também deve mostrar o tempo que falta ou que passou do prazo.

from datetime import date

atual = date.today().year
anoDeNascimeto = int(input('Digite o ano que você nasceu: '))
maiorIdade = 18
idadeUsuario = atual - anoDeNascimeto
quantoTempoFalta = maiorIdade - idadeUsuario
quantoTempoPassou = idadeUsuario - maiorIdade
print(idadeUsuario)

if idadeUsuario < 18:
    print('Ainda não está na hora de se alistar!')
    print(f'Faltam {quantoTempoFalta}')
elif idadeUsuario == 18:
    print('Está na hora de se alistar!')
elif idadeUsuario > 18:
    print('Passou da hora de se alistar!')
    print(f'Se passaram {quantoTempoPassou} anos')
