# Desafio 059
# Crie um programa que leia dois valores e mostre um menu na tela:
# [1] Somar
# [2] Multiplicar
# [3] Maior
# [4] Novos números
# [5] Sair do programa
# Seu programa deverá realizar a operação solicitada em cada caso.

from time import sleep

valorUm = int(input('Digite o primeiro valor: '))
valorDois = int(input('Digite o segundo valor: '))
escolha = 0

while escolha != 5:
    escolha = int(
        input(
            '\n [1] Somar \n [2] Multiplicar \n [3] Maior \n [4] Novos números \n [5] Sair do programa \n Digite a opção desejada: '
        )
    )
    if escolha == 1:
        resultado = valorUm + valorDois
        print(f'O resultado da soma dos numeros foi de {resultado}')
    elif escolha == 2:
        resultado = valorUm * valorDois
        print(f'O resultado da multiplicação dos numeros foi de {resultado}')
    elif escolha == 3:
        if valorUm > valorDois:
            print(f'O maior numero foi o {valorUm}')
        else:
            print(f'O maior numero é o {valorDois}')
    elif escolha == 4:
        valorUm = int(input('Digite o novo primeiro valor: '))
        valorDois = int(input('Digite o novo segundo valor: '))
    else:
        print('Opção inválida!')
    sleep(2)
print('Você digitou a opção 5 e saiu do programa!')
