# Desafio 070
# Crie um programa que leia o nome e o preço de vários produtos. O programa
# deverá perguntar se o usuário vai continuar. No final, mostre:
# - qual é o total gasto na compra;
# - quantos produtos custam mais de R$1000;
# - qual é o nome do produto mais barato.

print('-' * 60)
print('LOJA SUPER BARATÃO')
print('-' * 60)

continuar = 'S'
total = 0
qtMil = 0
nomeMaisBarato = ''
valorMaisBarato = 0
contador = 0

while continuar == 'S':
    nomeProduto = input('Nome do produto: ')
    valor = float(input('Preço: R$'))
    continuar = input('Quer adicionar mais produtos? [S/N] ').strip().upper()[0]
    contador += 1
    total += valor

    if valor > 1000:
        qtMil += 1

    if contador == 1:
        valorMaisBarato = valor
        nomeMaisBarato = nomeProduto
    elif valor < valorMaisBarato:
        valorMaisBarato = valor
        nomeMaisBarato = nomeProduto

print(total, qtMil, nomeMaisBarato)
