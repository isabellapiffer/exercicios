# Desafio 058
# Melhore o jogo em que o computador "pensa" em um número entre 0 e 10. Só que
# agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos
# palpites foram necessários para vencer.

import random

numero = random.randint(0, 10)

tentativa = int(
    input('Tente adivinhar o número que o computador escolheu entre 0 e 10: ')
)

numTentativas = 1

while numero != tentativa:
    numTentativas = numTentativas + 1
    if numero > tentativa:
        print('Erroooou!!! O numero é maior que sua tentativa....')
    else:
        print('Erroouuu!! O numero é menor que sua tentativa....')
    tentativa = int(input('Tente novamente: '))

print(f'Você acertou! O numero era {numero} e você chutou {numTentativas} vezes')
