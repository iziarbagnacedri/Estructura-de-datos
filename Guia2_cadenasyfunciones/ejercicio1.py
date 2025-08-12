#EJERCICIO 1

#Realizar una función que permita contar la cantidad total de caracteres alfabéticos, dígitos o caracteres
#especiales en una cadena

def contar_tipos(cadena):
    letras= 0 
    numeros = 0
    especiales = 0
    
    for i in cadena:
        if i.isalpha():
            letras += 1
        elif i.isdigit():
            numeros +=1
        elif not i.isspace():
            especiales +=1
    print("Cantidad de letras:",letras)
    print("Cantidad de numeros:",numeros)
    print("Cantidad de caracteres especiales:",especiales)
    return;

contar_tipos("yo tengo 9 amigos, 3 son mujeres y 6 son hombres!$")