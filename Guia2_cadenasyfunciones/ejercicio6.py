#EJERCICIO 6

#Realizar una función que, dada una cadena de caracteres, cuente la cantidad de cada uno de los caracteres
#que se encuentran en la cadena

def contar_caracteres(cadena):
    caracteres_contados = []
    for i in cadena:
        if i not in caracteres_contados: 
            contador = 0
            for j in cadena:
                if i == j:
                    contador +=1
            print("el caracter",i, "aparece",contador,"veces")
            caracteres_contados.append(i)
    return;

contar_caracteres("hola a todos me llamo iziar bagnacedri")
                    
        
              
            
    
        