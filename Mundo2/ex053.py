# Desafio 053
# Crie um programa que leia uma frase qualquer e diga se ela é um palíndromo,
# desconsiderando os espaços.

frase = str(input('Digite a frase/palavra ')).strip().upper()
sem_espaco = frase.replace(' ', '')
palindromo = ''

for c in range(len(sem_espaco) - 1, -1, -1):
    palindromo += sem_espaco[c]

if sem_espaco == palindromo:
    print(f'É palindromo, {sem_espaco}, {palindromo}')
else:
    print(f'Não é palindromo, {sem_espaco}, {palindromo}')
