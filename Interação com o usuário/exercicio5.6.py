var1 = input("Digite o valor da variável 1: ")
var2 = input("Digite o valor da variável 2: ")

print(f"Antes da troca: var1 = {var1}, var2 = {var2}")

var1, var2 = var2, var1

print(f"Depois da troca: var1 = {var1}, var2 = {var2}")
