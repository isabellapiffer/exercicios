# Exercício 021
# Leia o nome completo de uma pessoa e mostre:
# - o nome em maiúsculas;
# - o nome em minúsculas;
# - quantas letras ele tem ao todo (sem contar os espaços);
# - quantas letras tem o primeiro nome.
# NÍVEL: Intermediário

nomeCompleto = str(input('Digite seu nome completo: ')).strip()
nomeMaiusculo = nomeCompleto.upper()
nomeMinusculo = nomeCompleto.lower()
# nomeSemEspaco = nomeCompleto.replace(' ', '')
quantidadeLetras = len(nomeCompleto) - nomeCompleto.count(' ')
primeiroNome = nomeCompleto.find(' ')

print(nomeCompleto, nomeMaiusculo, nomeMinusculo, quantidadeLetras, primeiroNome)
