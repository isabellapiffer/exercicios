# Exercício 017
# Leia o nome de quatro alunos e sorteie um deles.
# NÍVEL: Difícil

import random

alunos = []

for aluno in range(4):
    alunos.append(input(f'Digite o nome do aluno {aluno + 1}: '))

sorteio = random.choice(alunos)
print(sorteio)
