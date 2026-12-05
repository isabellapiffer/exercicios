# Desafio 043
# Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu
# IMC (Índice de Massa Corporal) e mostre seu status, de acordo com a tabela:
# - Abaixo de 18.5: abaixo do peso
# - Entre 18.5 e 25: peso ideal
# - De 25 até 30: sobrepeso
# - De 30 até 40: obesidade
# - Acima de 40: obesidade mórbida

peso = float(input('Quantos kgs? '))
altura = float(input('Digite sua altura: '))
imc = peso / (altura * altura)

if imc < 18.5:
    print('Você está abaixo do peso normal')
elif 18.5 <= imc < 25:
    print('Você está na faixa de peso normal')
elif 25 <= imc < 30:
    print('Você está em sobrepeso!')
elif 30 <= imc < 40:
    print('Você está em obesidade')
elif imc >= 40:
    print('Você está em obesidade morbida!')

print(f'{imc:.2f}')
