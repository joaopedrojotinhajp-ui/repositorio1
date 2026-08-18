litros = float(input("Digite a quantidade de litros abastecidos: "))
preco_por_litro = float(input("Digite o preço do combustível por litro (em reais): "))

valor_total = litros * preco_por_litro

print(f"O valor total do abastecimento é: R$ {valor_total:.2f}")
