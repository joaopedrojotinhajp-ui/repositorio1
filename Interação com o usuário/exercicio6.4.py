idade = int(input("Digite sua idade: "))

idade_minima = 65

if idade < idade_minima:
    anos_faltantes = idade_minima - idade
    print(f"Faltam {anos_faltantes} anos para você se aposentar.")
else:
    print("Você já atingiu a idade mínima para aposentadoria!")
