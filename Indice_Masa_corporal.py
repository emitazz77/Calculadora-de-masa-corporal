print('Bienvenido este es un programa de calculo IMC ')
print('indice masa corporal')

altura = float(input('Ingrese su altura en cm '))

peso = int(input('Ingrese su peso en kg  '))

resultado = peso/altura

if resultado < 18 :
    print ('Estas muy delgado ')

elif (resultado>18 and resultado<30) :
    print ('Estas en un peso normal')
    
else :
    print('Estas en un peso superior al normal')
    
    


