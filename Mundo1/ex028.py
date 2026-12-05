# Exercício 028
# Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar
# 80 km/h, mostre uma mensagem dizendo que ele foi multado. A multa vai custar
# R$ 7,00 por cada km acima do limite.
# NÍVEL: Intermediário

velocidade = int(input('Qual velocidade do carro? '))
velocidadeMaxima = 80
multa = (velocidade - velocidadeMaxima) * 7

if velocidade > velocidadeMaxima:
    print('Você foi multado. A velocidade máxima é de {}Km/h'.format(velocidadeMaxima))
    print('O valor da multa é de R${:.2f}'.format(multa))
else:
    print(
        'Você estava dentro do limite de velocidade permitido de {}Km/h'.format(
            velocidadeMaxima
        )
    )
