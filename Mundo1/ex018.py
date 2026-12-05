# Exercício 018
# Leia o nome de quatro alunos e mostre uma ordem sorteada de apresentação.
# NÍVEL: Difícil

from random import shuffle

alunos = []

for aluno in range(4):
    alunos.append(input(f'Digite o nome do aluno {aluno + 1}: '))

shuffle(alunos)

print(alunos)

# Outra forma (sem laço):
from random import shuffle

alunoUm = input('Digite o nome do primeiro aluno: ')
alunoDois = input('Digite o nome do segundo aluno: ')
alunoTres = input('Digite o nome do terceiro aluno: ')
alunoQuatro = input('Digite o nome do quarto aluno: ')

alunos = [alunoUm, alunoDois, alunoTres, alunoQuatro]

shuffle(alunos)

print(alunos)
