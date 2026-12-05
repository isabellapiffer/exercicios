# Exercício 030
# Desenvolva um programa que pergunte a distância de uma viagem em km. Calcule o
# preço da passagem, cobrando R$ 0,50 por km para viagens de até 200 km e
# R$ 0,45 para viagens mais longas.
# NÍVEL: Intermediário

distancia = float(input('Digite a distância da viagem em Km: '))

if distancia <= 200:
    passagem = distancia * 0.50
else:
    passagem = distancia * 0.45

print(
    'O valor da passagem fica R${:.2f} para a distancia de {}Km'.format(
        passagem, distancia
    )
)
