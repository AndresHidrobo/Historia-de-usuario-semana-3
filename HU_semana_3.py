import funciones #Se importa el módulo de funciones para porder llamarlas cuando sea
import archivo
producto={}#Diccionario de productos
inventario=[]#Lista del inventario
ruta="inventario.csv"
#Banderas que controlan los ciclos
flag_0=True
flag_1=True
flag_11=True
flag_12=True
flag_3=True
flag_4=True
#Ciclo principal
while flag_0:
    try:
        print("""
        =============================
        Historia de usuario final
        =============================
        1. Agregar
        2. Mostrar
        3. Buscar
        4. Actualizar
        5. Eliminar
        6. Estadísticas
        7. Guardar CSV
        8. Cargar CSV
        9. Salir
        =============================""")
        option=int(input("\nIngrese una opción(#): "))#Solicita dato para continuar
        match option:
            case 1:
                try:
                    while flag_1:
                        nombre=input("\nIngrese nombre del producto: ").lower()
                        while flag_11:
                            precio=float(input("\nIngrese precio del producto: "))
                            if precio<=0:
                                print("\nIngrese un valor válido")
                                continue
                            while flag_12:
                                cantidad=int(input("\nIngrese cantidad de unidades disponibles del producto: "))
                                if cantidad<=0:
                                    print("\nIngrese una cantidad válida")
                                    continue
                                funciones.agregar_producto(inventario, nombre, precio, cantidad)
                                break
                            break
                        break                    
                except ValueError:
                    print("\nIngrese un valor correcto")
            case 2:
                if not funciones.existir(inventario):
                    continue
                funciones.mostrar_inventario(inventario)
            case 3:
                if not funciones.existir(inventario):
                    continue
                nombre=input("\nIngrese el nombre del producto que desea buscar: ").lower()
                funciones.buscar_producto(inventario, nombre)
                if not funciones.buscar_producto(inventario,nombre):
                    print("\nNo existe el producto dentro del inventario")
            case 4:
                if not funciones.existir(inventario):
                    continue
                nombre=input("\nIngrese el nombre del producto que desea cambiar: ").lower()
                if funciones.buscar_producto(inventario, nombre):
                    while flag_4:
                        try:
                            nuevo_precio=float(input("\nIngrese el nuevo precio del producto: "))
                            if nuevo_precio<=0:
                                print("\nIngrese un valor válido (mayor a 0)")
                                continue                            
                            nueva_cantidad=int(input("\nIngrese la nueva cantidad de productos en existencia: "))
                            if nueva_cantidad<=0:
                                print("\nIngrese una cantidad válida (mayor a 0)")
                                continue
                            funciones.actualizar_producto(inventario, nombre, nuevo_precio, nueva_cantidad)
                            break
                        except ValueError:
                            print("\nIngrese un dato válido")                        
            case 5:
                if not funciones.existir(inventario):
                    continue
                nombre=input("\nIngrese el nombre del producto que desea eliminar: ").lower()
                funciones.eliminar_producto(inventario, nombre)
            case 6:
                if not funciones.existir(inventario):
                    continue
                funciones.calcular_estadisticas(inventario)
            case 7:
                if not funciones.existir(inventario):
                    continue
                archivo.guardar_csv(inventario, ruta)
            case 8:
                ruta_extra=input("\nIngrese el nombre del archivo que desea cargar: ")
                archivo.cargar_csv(ruta_extra,[])
                
            case 9:
                print("\nSe terminó el proceso, adios")
                flag_0=False
            case _:
                print("\nIngrese una opción válida")
    except ValueError:
        print("\nIngrese una respuesta válida")