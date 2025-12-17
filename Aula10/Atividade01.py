# Atividade 01
def some_pares():
    resultado = num1 + num2
    return resultado
    
    
for i in range(3):
    try:
        num1 = int(input('Digite o numero: '))
        num2 = int(input('Digiteo numero: '))
        resultado = num1 + num2
    except ValueError:
        print('digite um numero valido')
    except KeyboardInterrupt:
        print('Ocorreu um erro')
    else:
        print(f'A soma do par é : {resultado}')