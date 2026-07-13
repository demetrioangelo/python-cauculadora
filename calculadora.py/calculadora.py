while True:
    entrada = input('Digite uma operação (ex: 10 + 5) ou "sair": ').strip()

    if entrada.lower() == 'sair':
        print('Encerrando.')
        break

    try:
        partes = entrada.split()

        if len(partes) != 3:
            raise ValueError("Formato inválido")

        a = float(partes[0])
        op = partes[1]
        b = float(partes[2])

        if op == '+':
            resultado = a + b
        elif op == '-':
            resultado = a - b
        elif op == '*':
            resultado = a * b
        elif op == '/':
            resultado = a / b
        else:
            raise ValueError("Operador inválido")

        if resultado.is_integer():
            resultado = int(resultado)

        print(resultado)

    except ZeroDivisionError:
        print("Erro: divisão por zero.")
    except Exception:
        print("Entrada inválida. Use o formato: número operador número")