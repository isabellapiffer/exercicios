# Exercício 001
# Leia um número inteiro e mostre o antecessor e o sucessor dele.
# NÍVEL: Fácil

cores = {
    'limpa': '\033[m',
    'azuleroxo': '\033[34;45m',
    'amareloeazul': '\033[33;44m',
    'pretoebranco': '\033[7;30m',
}

numero = int(input('Digite um mumero:'))
sucessor = numero + 1
antecessor = numero - 1

print(
    '{}O numero é {}, antes disso vem o {} e depois vem o {}{}'.format(
        cores['azuleroxo'], numero, antecessor, sucessor, cores['limpa']
    )
)

print(
    f'O numero é {numero}, antes disso vem o {numero - 1} e depois vem o {numero + 1}'
)
