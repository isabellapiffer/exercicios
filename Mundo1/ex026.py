# Exercício 026
# Leia o nome completo de uma pessoa e mostre o primeiro e o último nome.
# NÍVEL: Intermediário

nome = input('Digite seu nome: ').strip().title()
primeiroNome = nome.split()[0]
ultimoNome = nome.split()[-1]
print('O primeiro nome {}, o ultimo nome {}'.format(primeiroNome, ultimoNome))
