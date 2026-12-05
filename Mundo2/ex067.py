# Desafio 067
# Faça um programa que mostre a tabuada de vários números, um de cada vez, para
# cada valor digitado pelo usuário. O programa será interrompido quando o número
# solicitado for negativo.

num = int(input('Digite um número para ver a tabuada: '))
contador = 0

while contador < 10:
    if num <= -1:
        print('PROGRAMA TABUADA ENCERRADO! Volte sempre')
        break

    contador += 1
    tabuada = contador * num
    print(f'{num} * {contador} = {tabuada}')

    if contador == 10:
        contador = 0
        num = int(input('Digite um número para ver a tabuada: '))
