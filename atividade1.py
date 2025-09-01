# Exigência 1 de 6: Mensagem de Boas-Vindas
print("Bem-vindo ao Sistema do João Henrique Fraga")

# Exigência 2 de 6: Input do valor do plano e a idade do cliente

valorbase = float(input("Informe o valor base do plano: "))
idade_cliente = int(input("Informe a idade do cliente: "))

# Exigência 3 de 6: Regras de valores do enunciado
# Exigência 4 de 6: Implementar if, elif e else.
# (OBS: Não achei oportunidade pra implementar o else no código, até pensei de colocar tipo "else print("valor inválido, tente novamente")", mas fiquei receoso de fugir do que a questão pedia.
if idade_cliente >= 0 and idade_cliente < 4:
    porcentagem = 1
elif idade_cliente >= 4 and idade_cliente < 19:
    porcentagem = 1.5
elif idade_cliente >= 19 and idade_cliente < 29:
    porcentagem = 1.25
elif idade_cliente >= 29 and idade_cliente < 39:
    porcentagem = 2.25
elif idade_cliente >= 39 and idade_cliente < 49:
    porcentagem = 2.40
elif idade_cliente >= 49 and idade_cliente < 59:
    porcentagem = 3.50
elif idade_cliente >= 59:
    porcentagem = 6.0


# Exigência 5 de 6= Implementar o valorMensal
valorMensal = (porcentagem * valorbase)

print(f"O valor do plano é:R$ {valorMensal:.2f}")

