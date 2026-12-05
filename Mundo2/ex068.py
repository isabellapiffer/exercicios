# Desafio 068
# Faça um programa que jogue par ou ímpar com o computador. O jogo só será
# interrompido quando o jogador perder, mostrando o total de vitórias
# consecutivas que ele conquistou no final do jogo.

from random import randint

numeroJogador = int(input('Digite um número de 0 a 10: '))
soma = 0
vitoria = 0

perdeu = False

while not perdeu:
    escolhaJogador = input('Par ou impar? ').strip().upper()[0]
    numeroComputador = randint(0, 10)
    print(f'Você jogou: {numeroJogador}')
    print(f'Computador jogou {numeroComputador}')
    soma = numeroComputador + numeroJogador
    if soma % 2 == 0:
        resultado = 'P'
        if escolhaJogador == resultado:
            print('Você ganhou!')
            vitoria += 1
            numeroJogador = int(input('Digite um número de 0 a 10: '))
    else:
        resultado = 'I'
        if escolhaJogador == resultado:
            print('Você ganhou!')
            vitoria += 1
            numeroJogador = int(input('Digite um número de 0 a 10: '))

    if escolhaJogador != resultado:
        perdeu = True
        print(f'Você perdeu depois de ganhar {vitoria} vezes')
