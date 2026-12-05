# Desafio 056
# Desenvolva um programa que leia o nome, a idade e o sexo de quatro pessoas.
# No final, mostre:
# - a média de idade do grupo;
# - o nome do homem mais velho;
# - quantas mulheres têm menos de 20 anos.

somaIdade = 0
mediaIdade = 0
maisVelho = 0
qtMulheres = 0
nomeMaisVelho = ''

for c in range(0, 4):
    idade = int(input('Digite sua idade: '))
    sexo = str(input('Digite seu sexo: M ou F ').upper())
    nome = str(input('Digite seu nome '))

    somaIdade += idade

    if sexo in 'Ff' and idade < 20:
        qtMulheres += 1

    if sexo in 'Mm':
        if idade > maisVelho:
            maisVelho = idade
            nomeMaisVelho = nome

mediaIdade = somaIdade / 4

print(f'A média de idade é: {mediaIdade} anos')
print(f'O nome do homem mais velho é {nomeMaisVelho}, com {maisVelho} anos')
print(f'A quantidade de mulheres com menos de 20 anos é {qtMulheres}')
