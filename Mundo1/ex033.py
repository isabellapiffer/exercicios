# Exercício 033
# Pergunte o valor do salário de um funcionário e calcule o valor do aumento.
# Para salários superiores a R$ 1.250,00, o aumento é de 10%. Para salários
# inferiores ou iguais, o aumento é de 15%.
# NÍVEL: Intermediário

salario = float(
    input('Qual seu salario atualmente? R$: ').replace('.', '').replace(',', '.')
)

if salario > 1250:
    novoSalario = salario + (salario * 10 / 100)
else:
    novoSalario = salario + (salario * 15 / 100)

print('Seu salário subiu para: R${:.2f}'.format(novoSalario))
