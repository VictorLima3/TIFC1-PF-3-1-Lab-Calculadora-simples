print("=== CALCULADORA ===")

continuar = "s"

while continuar == "s":

    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    operacao = int(input("Escolha uma operação: "))

    if operacao < 1 or operacao > 4:
        print("Operação inválida. Digite novamente.") 
        operacao = int(input("Escolha uma operação: "))
        if operacao < 1 or operacao > 4:
            break

    primeiro_numero = float(input("Digite o primeiro número: "))
    segundo_numero = float(input("Digite o segundo número: "))

    if operacao == 1 :
         resultado = primeiro_numero + segundo_numero
         print(f"Resultado: {resultado}")

    elif operacao == 2 :
         resultado = primeiro_numero - segundo_numero
         print(f"Resultado: {resultado}")
    
    elif operacao == 3 :
         resultado = primeiro_numero * segundo_numero
         print(f"Resultado: {resultado}")
    
    elif operacao == 4 :
         if segundo_numero == 0 :
              print("Não é possível dividir por zero.")
         else:
              resultado = primeiro_numero / segundo_numero
              print(f"Resultado: {resultado}")


    continuar = input("Desja fazer outra operação? (s/n): ")

print("Calculadora encerrada.")