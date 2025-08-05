def calculadora():
    print("Calculadora simples")
    
    while True:
        try:
            num1 = float(input("Digite o primeiro número: "))
            operador = input("Digite a operação (+, -, *, /) ou 'sair' para encerrar: ")
            if operador.lower() == 'sair':
                print("Encerrando a calculadora. Até mais!")
                break
            num2 = float(input("Digite o segundo número: "))

            if operador == '+':
                resultado = num1 + num2
            elif operador == '-':
                resultado = num1 - num2
            elif operador == '*':
                resultado = num1 * num2
            elif operador == '/':
                if num2 == 0:
                    print("Erro: divisão por zero não é permitida.")
                    continue
                resultado = num1 / num2
            else:
                print("Operação inválida! Tente novamente.")
                continue

            print(f"Resultado: {resultado}\n")
        
        except ValueError:
            print("Por favor, digite um número válido.\n")

if __name__ == "__main__":
    calculadora()
