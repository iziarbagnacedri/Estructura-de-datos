#EJERCICIO 3

#Realizar una función que, dada una cadena de caracteres reemplace las letras minúsculas por mayúsculas y
#viceversa

def minusc_y_mayusc (cadena):
    cadena_nueva = ""
    for letra in cadena:
        if letra.islower():
            cadena_nueva += letra.upper()
            
        else:
            cadena_nueva += letra.lower()
            
    return cadena_nueva;

a = minusc_y_mayusc("Hola Python SOY ICHi")
print(a)