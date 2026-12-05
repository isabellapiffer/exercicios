# Desafio 045
# Crie um programa que faça o computador jogar Jokenpô com você.

import random
from time import sleep

print('-=' * 11)
opcoes = ['Pedra', 'Papel', 'Tesoura']
usuario = str(
    input('Vamos jogar Jokenpo. Digite pedra, papel ou tesoura: ').capitalize()
)
print('-=' * 11)
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!!!!!!')
print('-=' * 11)

escolha = random.choice(opcoes)

if escolha == 'Pedra' and usuario == 'Papel':
    print(f'Eu joguei {escolha}Você ganhou! Papel enbrulha a pedra')
elif escolha == 'Pedra' and usuario == 'Tesoura':
    print(f'Eu joguei {escolha}.Você perdeu! A pedra quebra a tesoura')
elif escolha == 'Pedra' and usuario == 'Pedra':
    print(f'Eu joguei {escolha}.Ninguem ganhou! Jogue novamente')
elif escolha == 'Papel' and usuario == 'Tesoura':
    print(f'Eu joguei {escolha}.Você ganhou! Tesoura corta o papel')
elif escolha == 'Papel' and usuario == 'Pedra':
    print(f'Eu joguei {escolha}.Você perdeu! Papel embrulha pedra!')
elif escolha == 'Papel' and usuario == 'Papel':
    print(f'Eu joguei {escolha}.Ninguem ganhou! Jogue novamente')
elif escolha == 'Tesoura' and usuario == 'Papel':
    print(f'Eu joguei {escolha}.Você perdeu! Tesoura corta papel')
elif escolha == 'Tesoura' and usuario == 'Pedra':
    print(f'Eu joguei {escolha}.Você ganhou! A pedra quebra a tesoura!')
elif escolha == 'Tesoura' and usuario == 'Tesoura':
    print(f'Eu joguei {escolha}.Ninguem ganhou! Jogue novamente!')
else:
    print('Opção inválida!')
