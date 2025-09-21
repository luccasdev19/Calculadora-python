while True : 

    numero1 = input ('Digite o primeiro numero: ')
    numero2 = input ('Digite o segundo numero: ')
    operador = input ('Digite o operador (+-*/)')

    numeros_validos = None
    numero1_float = 0
    numero2_float = 0

    try :
        numero1_float = float(numero1)
        numero2_float = float(numero2)
        numeros_validos = True 
    
    except : 
        numeros_validos = None

    if numeros_validos is None : 
        print ('Um dos numeros digitado são invalidos')
        continue 

    operadores_permitidos = ('+-*/')

    if operador not in operadores_permitidos : 
        print ('Operador invalido')
        continue 

    if len(operador) > 1 : 
        print ('Digite apenas um operador')
        continue

    print('Realizando a sua conta, por favor aguarde ... ')

    if operador == '+' : 
        print (f'{numero1_float} + {numero2_float}= {numero1_float + numero2_float}')
    elif operador == '-' : 
        print (f'{numero1_float} - {numero2_float}= {numero1_float - numero2_float}')
    elif operador == '/' : 
        print (f'{numero1_float} / {numero2_float}= {numero1_float / numero2_float} ')
    elif operador == '*' : 
        print (f'{numero1_float} * {numero2_float}= {numero1_float * numero2_float}')
    else : 
        print ('Nunca deveria ter chegado aqui')
    
    sair = input ('Deseja sair ? [s]im ').lower().startswith('s') # lower = deixa minusculo , startswith retornar True ou False
    if sair  is True : 
        break




