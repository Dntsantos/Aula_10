lst_vendas = []
resposta = 's'
venda = 1
tentativa = 1

while resposta != 'n':
    try:
        valor = float(input(f'Digite a {venda} venda: '))
    except ValueError:
        print('Informe apenas numeros')
    except KeyboardInterrupt:
        print('usuario encerrou')
        break
    else:
        lst_vendas.append(valor)
        resposta = input('Quer continuar [s/n]? ')[0].lower()
        venda += 1
    finally:
        print(f'tentativa {tentativa}')
        tentativa += 1