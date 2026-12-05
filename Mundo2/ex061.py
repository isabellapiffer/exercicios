# Desafio 061
# Refaça o desafio 051, lendo o primeiro termo e a razão de uma PA e mostrando
# os 10 primeiros termos da progressão, usando a estrutura while.

primeiro = int(input('Digite o primeiro termo: '))
razao = int(input('Digite a razão: '))

termo = primeiro
c = 1
total = 0
mais = 10

while mais != 0:
    total += mais
    while c <= total:
        print(termo)
        termo += razao
        c += 1
    mais = int(input('Quantos termos você quer mostrar a mais? (0 para sair) '))
print('Fim')
