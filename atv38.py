# Classificação de Temperatura de CPU com Risco
# Receba a temperatura da CPU e mostre o status:

# Até 50°C → “Normal”

# De 51°C a 70°C → “Atenção”

# Acima de 70°C → “Crítico”
# E se o valor for negativo ou acima de 150°C, exiba “Erro: leitura inválida.”
temp = int(input("Digite a temperatura da CPU: "))

if temp > 0 and temp <= 50:
    print("Normal.")
elif temp >= 51 and temp <= 70:
    print("Atenção.")
elif temp > 70 and temp <= 150:
    print("Crítico.")
elif temp > 150 or temp < 0:
    print("Erro: leitura inválida.")