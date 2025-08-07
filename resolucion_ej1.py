
def buscar_producto(productos, codigo):
    for i in range(len(productos)):
        if productos[i] == codigo:
            return i
    return -1

# Tu solución debe ir aquí

from random import randint

def vender_productos(ruta,cantidad):
    
    if cantidad < 0:
        print ("la cantidad debe ser positiva")
        return;
    
    productos, cantidades = [], []
    productos_hist, cantidades_hist = [], []
    
    try:
        with open (ruta, "r") as archivo:
            for linea in archivo:
                partes = linea.split(":")
                codigo = int(partes[0])
                cant = int(partes[1])
                     
                if codigo > 0:  # item de inventario
                            productos.append(codigo)
                            cantidades.append(cant)
                else:  # item de historial
                    productos_hist.append(-codigo)
                    cantidades_hist.append(cant)

    except FileNotFoundError:
        # inventario inicial por defecto
        for i in range(10):
            productos.append(1000 + i)
            cantidades.append(100)


    for i in cantidades:
        if i < 0:
            raise ValueError("las cantidades deben ser positivas");
        

    #ventas aleatorias
    
    for c in range (cantidad):
        indice = randint(0,len(productos)-1)
        cod = productos[indice]
        venta = randint(1,5)
        
        if cantidades[indice] >= venta:
            cantidades[indice] -= venta
        else:
            venta = cantidades[indice]
            cantidades[indice] = 0
            
        print ("se vendieron",venta,"unidades de", cod)
        
        if venta > 0:
            pos = buscar_producto(productos_hist, cod)
            if pos == -1:
                productos_hist.append(cod)
                cantidades_hist.append(venta)
            else:
                cantidades_hist[pos] += venta
                
    #actualizar los datos nuevos en txt
    
    with open (ruta, "w") as f:
        for i in range (len(productos)):
            f.write(str(productos[i]) + ":" + str(cantidades[i]) + "\n")  #inventario
                
        for i in range (len(productos_hist)):
            f.write(str(-productos_hist[i]) + ":" + str(cantidades_hist[i]) + "\n") #historial
            
    #indice rotación
                   
    total_vendido = sum(cantidades_hist)
    productos_diferentes = len(productos_hist)

    if productos_diferentes > 0:
        ind = total_vendido / productos_diferentes
        print("El índice de rotación es: " + str(ind))
    else:
        print("No se vendió ningún producto")
        
    return;

        
#######################################################

    
vender_productos("inventario.txt", 3)
    