#Faça um programa que calcule o desconto de uma compra feita em uma loja.
# O programa deve ler o valor das compras e calcular o valor do desconto obedecendo os seguintes percentuais:
# 2% de desconto se a compra for menor ou igual que R$2.000,00;
# 3% de desconto se a compra for maior que R$ 2.000,00 e menor ou igual a R$ 3.000,00;
# 5% de desconto se for maior que R$ 3.000,00 e menor ou igual a R$ 5.000,00;
# 10% de desconto para compras acima de R$ 5.000,00.
# O programa deverá exibir o valor da compra, o valor do desconto e o total a pagar.


compra = float(input("Digite o valor da compra : "))

if compra <= 2000:
    desconto = compra * 0.02
elif compra <= 3000:
    desconto = compra * 0.03
elif compra <= 5000:
    desconto = compra * 0.05
else:
    desconto = compra * 0.10


pagar = compra - desconto

print(f"Valor da Compra: R$ {compra:.2f} - Valor do desconto: R$ {desconto:.2f} - Valor a Pagar: R$ {pagar:.2f}")