#****************************************************
#Origen y concepto de los tipos booleanos
#****************************************************

# 1. George Boole desarrollo el algebra booleana
# 2. El algebra de Boole se encarga de evaluar los operaciones logicas de verdad y falsedad

#****************************************************
#Valores posibles de un tipo de dato bool
#****************************************************

print('')
print('Valor Booleano logico que representa un resultado cierto o verdadero:', True)
print('Valor Booleano logico que representa un resultado que no es cierto o falso:', False)

#****************************************************
#Como crear variables de tipo booleano
#****************************************************

print('')
tiene_licencia_conducir = True
tiene_documento_identidad = False

print('Impresion del valor de la variable "Tiene Licencia de Conducir":', tiene_licencia_conducir)
print('Impresion del valor de la variable "Tiene Documento de Identidad":', tiene_documento_identidad)

#**************************************************************************************
#Como obtener valores booleanos a travez de la evaluacion de expresiones logicas
#**************************************************************************************

#Con operadores de comparacion
"""
1. Igual a (==)
2. Distinto de (!=)
3. Mayor que (>)
4. Menor que (<)
5. Mayor o igual que (>=)
6. Menor o igual que (<=)
"""

print('')
valor_izquierdo = 7
valor_derecho = 33

print('Resultado de evaluar si la variable "Valor Izquierdo" es igual a la variable "Valor Derecho":', (valor_izquierdo == valor_derecho) ) #False
print('Resultado de evaluar si la variable "Valor Izquierdo" es distinta a la variable "Valor Derecho":', (valor_izquierdo != valor_derecho)) #True
print('Resultado de evaluar si la variable "Valor Izquierdo" es mayor que la variable "Valor Derecho":', (valor_izquierdo > valor_derecho)) #False
print('Resultado de evaluar si la variable "Valor Izquierdo" es menor que la variable "Valor Derecho":', (valor_izquierdo < valor_derecho)) #True
print('Resultado de evaluar si la variable "Valor Izquierdo" es mayor o igual que la variable "Valor Derecho":', (valor_izquierdo >= valor_derecho)) #False
print('Resultado de evaluar si la variable "Valor Izquierdo" es menor o igual que la variable "Valor Derecho"', (valor_izquierdo <= valor_derecho)) #True

#Conoperadores logicos
"""
1. and (Devuelve "True" si ambas expresiones son "True")
2. or (Devuelve "True" si por lo menos unas de sus empresiones son "True")
3. not (Invierte el valor booleano cambiando el valor "True" a "False" y el valor "False" a "True")
"""

print('')
a = True
b = False

print('Resultado de evaluar "a and b":', (a and b)) #False
print('Resultado de evaluar "a or b":', (a or b)) #True
print('Resultado de evaluar "not a"', (not a)) #False
print('Resultado de evaluar "not b"', (not b)) #True

#**************************************************************************************
#Valores booleanos en el uso de estructuras de control
#**************************************************************************************

#Con una estructura if else
print('')
edad = 18

if edad >= 18:
    print('Usted es mayor de edad')
else:
    print('Usted es menor de edad')

#Con una estructura de control while
print('')
contador = 0
while contador <= 5:
    print('El valor actual de la variable contador es:', contador)
    contador += 1

#**************************************************************************************
#Conversion de valores de otros tipos de datos a booleano
#**************************************************************************************

#Valores conciderados como Falsy
"""
1. False (El valor booleano False)
2. None (El valor null)
3. 0 (El cero entero)
4. 0.0 (El cero Flotante)
5. "" (Cadena Vacia)
6. [] (Lista vacia)
7. () (Tupla vacia)
8. {} (Diccionario o Set vacio)

y cualquier otro valor distinto a los anteriores se concidera como "Truthy"
"""

print('')
print('Conversion a tipo bool del 7 entero:', bool(7)) #True
print('Conversion a tipo bool del 0 entero:', bool(0)) #False
print('Conversion a tipo bool de una cadena vacia:', bool("")) #False
print('Conversion a tipo bool de una cadena no vacia:', bool("hola")) #True
print('Conversion a tipo bool de una lista vacia:', bool([])) #False
print('Conversion a tipo bool de una lista no vacia:', bool([33, 3])) #True

#**************************************************************************************
#Tipos de datos booleanos como una subclase de los tipos de datos enteros
#**************************************************************************************

print('')
print('Resultado booleano de evaluar "True" + 6:', (True + 6)) #Esto nos devolvera 7 porque True es igual a 1
print('Resultado booleano de evaluar "False" + 33:', (False + 33)) #Esto nos devolvera 33 porque False es igual a 0