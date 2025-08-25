nivel = int(input("Qual o nível do Professor(1 ou 2)?"))
horas_aula = int(input("Quantas horas o Professor trabalhou?"))

if nivel == 1:
    valor_hora = 56.00
elif nivel == 2:
    valor_hora = 66.00
else:
    print("Nível inválido. Digite 1 ou 2.")

salario_base = horas_aula * valor_hora
dsr = salario_base * 0.15

salario_total = salario_base + dsr

print(f"Salário base: R${salario_base}")
print(f"DSR (15%): R${dsr}")
print(f"Salário total do professor: R${salario_total}")