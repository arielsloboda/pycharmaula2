#  Escreva um programa que leia a idade de uma pessoa e, se a idade digitada for 21 ou mais anos, imprima a idade juntamente com a mensagem "Você já é maior de 21 anos".

idade = int(input("Qual sua idade?"))

if idade >= 21:
    print("Você é maior de 21 anos")
else:
    print(f"Você tem {idade} anos, você menor de 21 anos")