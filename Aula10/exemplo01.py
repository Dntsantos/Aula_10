def calcula_atingimento(v, m):
    r = v / m
    return r

for num in range(1, 4):
    try:
        venda = float(input('informe o valor da venda: '))
        meta = float(input('Informe a meta: '))
        resultado = calcula_atingimento(venda, meta)
        print(f'Resultado: {resultado} ')
    except ValueError:
        print('\nDigite apenas numeros')
    except ZeroDivisionError:
        print('\nErro a meta nao pode ser zero')

def calcula_atingimento(v, m):
    r = v / m
    return r

for num in range(1, 4):
    try:
        venda = float(input('informe o valor da venda: '))
        meta = float(input('Informe a meta: '))
        resultado = calcula_atingimento(venda, meta)
    except ValueError:
        print('\nDigite apenas numeros')
    except ZeroDivisionError:
        print('\nErro a meta nao pode ser zero')
        exit()
    except KeyboardInterrupt:
        print('\nOperação finalizada pelo usuario')
    else:
        print(f'Resultado: {resultado}% ')
    finally:
        print('Operação Encerrada0')

