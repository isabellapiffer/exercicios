# Exercício 025
# Leia uma frase e mostre quantas vezes a letra A aparece, em que posição ela
# aparece pela primeira vez e em que posição aparece pela última vez.
# NÍVEL: Intermediário

frase = input('Digite uma frase qualquer: ').upper().strip()
letraA = frase.count('A')
primeiraA = frase.find('A')
ultimaA = frase.rfind('A')
print(
    'Tem {} letras A, a primeira está na posicao {} e a ultima na posicao {}'.format(
        letraA, primeiraA + 1, ultimaA + 1
    )
)

# Outra forma (aqui as posições começam em 0):
frase = input('Digite uma frase qualquer: ')
maiuscula = frase.upper()
letraA = maiuscula.count('A')
primeiraA = maiuscula.find('A')
ultimaA = maiuscula.rfind('A')
print(
    'Tem {} letras A, a primeira está na posicao {} e a ultima na posicao {}'.format(
        letraA, primeiraA, ultimaA
    )
)
