# Exercício 006
# Leia quanto a pessoa tem em reais e mostre quantos dólares ela consegue
# comprar (cotação usada: R$ 3,27).
# NÍVEL: Fácil

real = float(input('Qual valor você tem em real para conversão: R$ '))
dolar = 3.27
conversaoDolar = real / dolar
print('Você pode comprar {:.2f} dolares'.format(conversaoDolar))
