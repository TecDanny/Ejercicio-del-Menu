inventario ={}

while True:
    print("\n----MENÚ----")
    print("1.Agregar producto")
    print("2.Buscar producto")
    print("3.Actualizar precio")
    print("4.Actualizar cantidad")
    print("5.Eliminar producto")
    print("6.Mostrar inventario")
    print("7.Total del inventario")
    print("8.Producto con mayor valor")
    print("9.Salir")
    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        codigo = input("Ingrese el código del producto: ")
        if codigo in inventario:
            print("El producto ya existe")
        else:
            nombre = input("Ingrese el nombre del producto: ")
            precio = float(input("Ingrese el precio: "))
            cantidad = int(input("Ingrese la cantidad disponible: "))   
            
            inventario[codigo] = {
                "nombre": nombre,
                "precio":precio,
                "cantidad":cantidad

            }
            print(" El producto esta agregado ")

    elif opcion == "2":
        codigo = input(" Codigo para buscar ")
        if codigo in inventario:
            print(inventario[codigo])
        else:
            print(" El producto no existe ")

    elif opcion == "3":
        codigo = input("Código")
        if codigo in inventario:
            nuevoPrecio = float(input(" Nuevo precio: "))
            inventario[" Precio actualizado "]
        else:
            print(" Producto no existe ")

    elif opcion == "4":
        codigo = input("Código") 
        if codigo in inventario:
            nuevaCantidad = int(input(" Nueba cantidad "))
            inventario[codigo]["cantidad"] = nuevaCantidad
            print(" Cantidad actualizada ")
        else:
            print(" Producto no existe ")

    elif opcion == "5":
        codigo = input(" Código: ")
        if codigo in inventario:
            del inventario[codigo]  
            print(" El producto esta eliminado " )
        else:
            print(" El producto no existe ")

    elif opcion == "6": 
        if len(inventario) == 0:
            print(" El inventario está vacío")
        else:
            print("\n---Inventario---")
            for codigo, productos in inventario.items():
                print("*********")
                print("Código: ",codigo)
                print("Nombre: ",productos["nombre"])
                print("Precio: ",productos["precios"])
                print("Cantidad: ",productos["cantidad"])    
    elif opcion == "7":
        total = 0
        for productos in inventario.values():
            total += productos["precio"]*productos["cantidad"]
            print(" El valor total del inventario es: ",total)

    elif opcion == "8":
        if len(inventario) == 0:
            print(" El inventario está vacío.") 
        else:
            mayorValor = 0
        for codigo, productos in inventario.items():
            valor = productos["Precio"]
            if valor > mayorValor:
                mayorValor = valor
                print("El producto con mayor valor es: ",productos("nombre"))

    elif opcion == "9":
        print("Gracias por usar el sistema ")
        break
    else:
        print("Numero de opcion incorrecta")
        





             

