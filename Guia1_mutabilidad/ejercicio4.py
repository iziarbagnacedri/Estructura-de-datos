#EJERCICIO 4

#Desarrolle una función que reciba tres parámetros: una cadena de texto, 
# una posición i (donde i debe ser menor que la longitud de la cadena) 
# y un carácter. La función debe retornar una nueva cadena donde el carácter en la posición i de la cadena original ha sido reemplazado por el carácter proporcionado como
#argumento

def funcion(cadena, i, caracter):
    if i > len(cadena):
        print("la posicion ingresada debe ser menor a la longitud de la cadena")
        return None;
        
    nueva_cadena = cadena[:i]+ caracter + cadena[i+1:]
    print(nueva_cadena)
    return;

funcion("hola",0,"j")


        

