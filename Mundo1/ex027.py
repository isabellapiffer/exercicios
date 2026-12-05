# Exercício 027
# Escreva um programa que faça o computador "pensar" em um número inteiro entre
# 0 e 5 e peça para o usuário tentar descobrir qual foi o número escolhido.
# O programa deverá escrever na tela se o usuário venceu ou perdeu.
# NÍVEL: Difícil

from random import randint

numeroAleatorio = randint(0, 5)
tentativa = int(input('de 0 a 5, qual numero você acha que foi sorteado? '))

if numeroAleatorio == tentativa:
    print('Você acertou! O numero aleatório era {}'.format(numeroAleatorio))
else:
    print('Infelizmente você errou! O numero sorteado foi {}'.format(numeroAleatorio))
