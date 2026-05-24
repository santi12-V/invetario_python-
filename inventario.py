#matriz del inventario 

inventario = [
    ["A01", "Arroz", 10, 20],  #cree una matriz con el codigo inventario donde guarda el codigo, nombre, stock actual y stock minimo requerido 
    ["A02", "Aceite", 30, 15],
    ["A03", "azucar", 5, 10],
    ["A04", "cafe", 12, 12],
    ["A05", "leche", 7, 15],
]

#funcion para calcular pedido 

def calcular_pedido(stock_actual, stock_minimo): #creo esta funcion para calcular el pedido, recibe el stock actual y el stock minimo
    if stock_actual < stock_minimo: #si el stock actual es menor que el stock minimo, se calcula el pedido restando el stock actual al stock minimo 
        return stock_minimo - stock_actual #se calcula la cantidad que hace falta para pedir 
    
    else:
        return 0    #si el stock es suficiente, deuvelve a 0 
    

    
    
    #recorrer la matriz 
    
for articulo in inventario: #recorre cada articulo del inventario 
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo) #calcula el pedido utlizando la funcion calcular_pedido, pasando el stock actual y el stock minimo como argumentos
    print(f"Artículo: {nombre}, Pedido: {pedido}")  #imprime el nombre del articulo y la cantidad a pedir, utlizando una cadena formateada para mostrar la informacion de manera clara
    print("--------------------")
        
        