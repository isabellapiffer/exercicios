# Desafio 049
# Refaça o desafio 009, mostrando a tabuada de um número que o usuário escolher,
# só que agora utilizando um laço for.

tabuada = int(input('Digite um valor para ver a tabuada: '))

for c in range(1, 11):
    resposta = tabuada * c
    print(resposta)
