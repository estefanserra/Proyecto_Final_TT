"""
Proyecto integrador curso de python
"""
nproductos=[] # Sólo incluye los nombres, es para agilizar búsquedas y simplificar validaciones
productos=[]
while True:
    print("""
      1. Nuevo producto
      2. Buscar producto
      3. Eliminar producto
      4. Lista de productos
      5. Salir""")
    opcion=input("\n Elija una opción: ")
    match opcion:
        case "1":
            while True:
    # La salida es en el nombre porque si los datos son inválidos vuelve a pedir nombre
                print("\n Ingrese * en el nombre para volver al menú principal \n")
    # validación entrada de producto
                nproducto=input("Nombre del producto: ")
                nproducto=nproducto.strip() # Elimino los espacios al principio y al final
                nproducto=nproducto.capitalize() # Le doy formato para evitar confusiones
                while "  " in nproducto:
                    nproducto=nproducto.replace("  "," ") # Saca los espacios de más entre palabras
                if nproducto=="*":
                    break
    # Validación de existencia previa para evitar duplicados
                elif nproducto in nproductos:
                    print("Error: El producto ya existe")        
                else:
                    categoria=input("categoria: ")
                    categoria=categoria.strip()
                    categoria=categoria.capitalize()
                    while "  " in categoria:
                        categoria=categoria.replace("  "," ")
                    precio=input("precio: ")
                    if nproducto=="" or categoria=="" or precio=="" or precio.isdigit()==False:
                        print("Error: Todos los campos deben estar completos y el precio ser un valor entero y positivo")
                    elif int(precio)==0:
                        print("Error: El valor del precio debe ser mayor que 0")
                    else:
                        precio=int(precio)
                        producto=[nproducto,categoria,precio]
                        productos.append(producto)
                        nproductos.append(nproducto)
                        print(productos)
        case "2":
            busqueda=input("Ingrese el producto a buscar: ")
            busqueda=busqueda.strip()
            busqueda=busqueda.capitalize()
            while "  " in busqueda:
                busqueda=busqueda.replace("  "," ")
            if busqueda in nproductos:
                i=0
                for producto in productos:
                    if productos[i][0]==busqueda:
                        print("Producto encontrado \n")
                        print("Producto \t Categoría \t Precio")
                        print(f"{productos[i][0]} \t \t {productos[i][1]} \t \t{productos[i][2]}")
                    else:
                        i+=1
            else:
                print("El producto no se encuentra en la lista")
        case "3":
            eliminar=input("Ingrese el producto a eliminar: ")
            eliminar=eliminar.strip()
            eliminar=eliminar.capitalize()
            while "  " in eliminar:
                eliminar=eliminar.replace("  "," ")
            if eliminar in nproductos:
                i=0
                for producto in productos:
                    if productos[i][0]==eliminar:
                        productos.pop(i)
                        nproductos.pop(i)
                        print("Producto eliminado")
                    else:
                        i+=1
            else:
                print("El producto no se encuentra en la lista")
        case "4":
            print("Producto \t \t Categoría \t \t Precio")
            i=0
            for producto in productos:
                print(f"{productos[i][0]} \t \t {productos[i][1]} \t \t {productos[i][2]}")
                i+=1
        case "5":
            print("Saliendo...")
            break
        case _:
            print("Por favor elija una opción válida")