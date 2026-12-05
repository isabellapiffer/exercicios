# Desafio 057
# Faça um programa que leia o sexo de uma pessoa, mas só aceite os valores
# 'M' ou 'F'. Caso esteja errado, peça a digitação novamente até ter um valor
# correto.

sexo = (
    str(input('Digite M para sexo masculino e F para sexo feminino: '))
    .upper()[0]
    .strip()
)

while sexo not in 'MmFf':
    sexo = str(input('Dados inválidos. Digite somente F ou M ')).upper()[0].strip()
print(f'Sexo {sexo} registrado com sucesso!')
