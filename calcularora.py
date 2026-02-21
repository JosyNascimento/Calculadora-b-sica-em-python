# Este código calcula as operações básicas das funções da calculadora.

def somar(x, y):
    return x + y

def subtrair(x, y):
    return x - y

def multiplicar(x, y):
    return x * y

def dividir (x, y):
    if y == 0:
        return "Erro! Divisão por zero não é permitida."
    else:
        return x / y
    
    
def calculadora():
    print("\nSelecione a operação:\n")
    print("1. Adição")
    print("2. Subtração")
    print("3. Multiplicação")
    print("4. Divisão")
    print("5. Sair")

    while True:
        escolha = input("Digite a opção (1/2/3/4/5): ")

        if escolha in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Pimeiro número: "))
                num2 = float(input("Segundo número: "))
            except ValueError:
                    print("Erro! Por favor, digite um número.")
                    continue

            if escolha == '1':
                    print(num1, "+", num2, "=", somar(num1, num2))
            elif escolha == '2':
                    print(num1, "-", num2, "=", subtrair(num1, num2))
            elif escolha == '3':
                    print(num1, "*", num2, "=", multiplicar(num1, num2))
            elif escolha == '4':
                    resultado = dividir(num1, num2)
                    print(num1, "/", num2, "=", resultado)

            elif escolha == '5':
                    print(" Saindo da calculadora.")
                    break
            else: print("E escolha inválida. por favor, escolha uma opção válida.")

calculadora()



