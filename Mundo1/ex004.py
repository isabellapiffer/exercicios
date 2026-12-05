# Exercício 004
# Leia uma medida em metros e mostre ela convertida em centímetros, milímetros,
# quilômetros, hectômetros, decâmetros e decímetros.
# NÍVEL: Fácil

metros = float(input('Digite quantos metros:'))
centimetros = metros * 100
milimetros = metros * 1000
kilometros = metros / 1000
hectometros = metros / 100
decametros = metros / 10
decimetros = metros * 10

print(
    '{} metros, convertidos em {} centimetros e em {} milimetros em km {}, em hecto {}, em deca {}, em deci {}'.format(
        metros, centimetros, milimetros, kilometros, hectometros, decametros, decimetros
    )
)
