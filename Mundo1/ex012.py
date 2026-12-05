# Exercício 012
# Um carro alugado custa R$ 60,00 por dia e R$ 0,15 por km rodado. Leia quantos
# km foram percorridos e por quantos dias o carro foi alugado, e mostre o total
# a pagar.
# NÍVEL: Intermediário

# KM percorrido
# Quantidade de dias que foi alugado
# Preco pra pagar = 60 reais  acada 0.15km

km = float(input('Digite a quantidade de km percorrido: '))
dias = int(input('Digite quantos dias o carro foi alugado: '))

valorDia = dias * 60
valorKm = km * 0.15

total = (dias * 60) + (km * 0.15)

print(
    'O total a pagar por {} dias, após percorrer {}km, fica no total de {:.2f}'.format(
        dias, km, total
    )
)
