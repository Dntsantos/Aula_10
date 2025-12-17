# Atividade 01
def some_pares():
    for i in range(3):
        try:
            num1 = int(input('Digite o numero: '))
            num2 = int(input('Digiteo numero: '))
            
            resultado = num1 + num2
            print(f'A soma do par é : {resultado}')
        except ValueError:
            print('digite um numero valido')
        except Exception as e:
            print('Ocorreu um erro')
        else:
             print(f'A soma do par é : {resultado}')