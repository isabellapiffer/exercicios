# Desafio 047
# Crie um programa que mostre na tela todos os números pares que estão no
# intervalo entre 1 e 50.

for contador in range(1, 51):
    if contador % 2 == 0:
        print(f'{contador} é par')

# Outra forma:
for n in range(2, 51, 2):
    print(n, end=' ')
print('Acabou!')
