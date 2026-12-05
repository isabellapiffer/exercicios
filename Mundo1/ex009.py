# Exercício 009
# Leia o salário de um funcionário e mostre o novo salário com 15% de aumento.
# NÍVEL: Intermediário

salario = float(input('Digite seu salário: '))
salarioComAumento = salario + (salario * 15 / 100)
# salarioComAumento = salario * 1.15
print(salarioComAumento)
