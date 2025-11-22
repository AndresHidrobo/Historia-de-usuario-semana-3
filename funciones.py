def existir(inventario):
    if not inventario:
        print("\nEl inventario está vacio")
        return False
    return True

def agregar_producto(inventario, nombre, precio, cantidad):
    if buscar_producto(inventario, nombre):
        print("Ya existe este producto")
        return False
    else:
        producto = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
        inventario.append(producto)
        return print("\nSe guardaron los datos correctamente")

def mostrar_inventario(inventario):
    for producto in inventario:
        print("\n",producto)
    return

def buscar_producto(inventario, nombre):
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            print(producto)
            return True
    return None

def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():            
            producto["precio"] = nuevo_precio
            producto["cantidad"] = nueva_cantidad
            return print("\nSe actualizo la información del producto")
    print("\nNo existe el producto en el inventario")
    return False

def eliminar_producto(inventario, nombre):
    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            inventario.remove(producto)
            print("\nSe eliminó el producto correctamente")
            return True
    print("\nNo existe el producto")
    return False

def calcular_estadisticas(inventario):
    unidades_totales=0
    valor_total=0
    max_precio=0
    max_stock=0
    mas_caro=[]
    mas_stock=[]
    for producto in inventario:
        unidades_totales=unidades_totales+producto["cantidad"]
        valor_total=float(valor_total+(producto["precio"]*producto["cantidad"]))
        if producto["precio"]>max_precio:
            max_precio = producto["precio"]
        if producto["cantidad"]>max_stock:
            max_stock = producto["cantidad"]
    for producto in inventario:
        if producto["precio"]==max_precio:
            mas_caro.append((producto["nombre"],
                            producto["precio"]))
    for producto in inventario:
        if producto["cantidad"]==max_stock:
            mas_stock.append((producto["nombre"],
                            producto["cantidad"]))
    parametros={
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": mas_caro,
        "producto_con_mayor_stock": mas_stock,
    }
    return print(parametros)