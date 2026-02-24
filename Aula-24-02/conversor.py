# ====================================
# CONVERSOR DE TEMPERATURA
# Exercício - Aula 24/02/2026 - Engenharia de Software
# ====================================

def menu():
    """
    RF1: Questionar se a conversão é de C > F ou F > C
    """
    print("Escolha a conversão:")
    print("1. Celsius → Fahrenheit")
    print("2. Fahrenheit → Celsius")
    escolha = input("Digite a opção (1 ou 2): ")
    print("="*40)
    return escolha

def celsiusFahrenheit(c):
    """
    RF3: Converter Celsius para Fahrenheit
    Fórmula: F = (C × 9/5) + 32
    """
    return (c * 9/5) + 32

def fahrenheitCelsius(f):
    """
    RF3: Converter Fahrenheit para Celsius
    Fórmula: C = (F - 32) × 5/9
    """
    return (f - 32) * 5/9

# ====================================
# PROGRAMA PRINCIPAL
# ====================================
def main():
    print("="*40)
    print("  CONVERSOR DE TEMPERATURA")
    print("="*40)

    escolha = menu()

    if escolha == "1":
        """
        RF2: Receber o dado da temperatura
        """
        c = float(input("Digite a temperatura em Celsius: "))
        """
        RF3: Realizar a conversão e exibir o resultado
        """
        f = celsiusFahrenheit(c)
        print("="*40)
        print(f"{c:.1f}°C é igual a {f:.1f}°F")
    elif escolha == "2":
        """
        RF2: Receber o dado da temperatura
        """
        f = float(input("Digite a temperatura em Fahrenheit: "))
        """
        RF3: Realizar a conversão e exibir o resultado
        """
        c = fahrenheitCelsius(f)
        print("="*40)
        print(f"{f:.1f}°F é igual a {c:.1f}°C")
    else:
        print("Opção inválida. Por favor, escolha 1 ou 2.")
        print("="*40)

main()