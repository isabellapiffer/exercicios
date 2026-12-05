# Desafio 040
# Crie um programa que leia duas notas de um aluno e calcule sua média,
# mostrando uma mensagem no final, de acordo com a média atingida:
# - Média abaixo de 5.0: REPROVADO
# - Média entre 5.0 e 6.9: RECUPERAÇÃO
# - Média 7.0 ou superior: APROVADO

notaUm = float(input('Qual primeira nota? '))
notaDois = float(input('Qual segunda nota? '))
media = (notaUm + notaDois) / 2

if media >= 7:
    print('Você foi aprovado!')
elif 5 <= media < 6.9:
    print('Você está em recuperação')
else:
    print('Reprovado')
