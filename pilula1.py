import math

assistantes = int(input("Assinates atuais: "))
mensalidade = float(input("Valor da mensalidade: "))
taxa = float(input("Taxa de crescimento mensal(%): "))/100
meses = int(input("Meses de projeção: "))

#processamento

assistantes_finais = assistantes * math.pow((1+taxa), meses)
receita_final = assistantes_finais * mensalidade

#saida

print(f"Assinantes estimados: {assistantes_finais:.0f}")
print(f"Receita mensal estimada R$: {receita_final:.2f}")