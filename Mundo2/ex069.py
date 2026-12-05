# Desafio 069
# Crie um programa que leia a idade e o sexo de várias pessoas. A cada pessoa
# cadastrada, o programa deverá perguntar se o usuário quer ou não continuar.
# No final, mostre:
# - quantas pessoas têm mais de 18 anos;
# - quantos homens foram cadastrados;
# - quantas mulheres têm menos de 20 anos.

continuar = 'S'
print('CADASTRE UMA PESSOA')
print('-=' * 50)

qtHomens = 0
qtMulheresMenosVinteAnos = 0
qtMaiorIdade = 0

while continuar == 'S':
    idade = int(input('Idade: '))
    sexo = input('Sexo: [M/F] ').strip().upper()[0]
    print('-=' * 50)
    continuar = input('Quer continuar cadastrando? [S/N] ').strip().upper()[0]

    if sexo in 'M':
        qtHomens += 1

    if idade > 18:
        qtMaiorIdade += 1

    if sexo in 'F':
        if idade < 20:
            qtMulheresMenosVinteAnos += 1

print(qtMaiorIdade, qtMulheresMenosVinteAnos, qtHomens)
