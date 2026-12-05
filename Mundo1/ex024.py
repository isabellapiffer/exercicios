# Exercício 024
# Leia o nome completo de uma pessoa e diga se ela tem 'Silva' no nome.
# NÍVEL: Intermediário

nome = str(input('Digite seu nome completo: '))
temSilva = 'SILVA' in nome.upper()
print(temSilva)
