import csv
import os

# --- Variables Globales ---
RUTA_CSV = 'inventario.csv'
inventario_global = [] 
ENCABEZADO = ["nombre", "precio", "cantidad"]

# --- Tu Función Original 'guardar_csv' (Sin Cambios) ---
def guardar_csv(inventario_nuevo, ruta):
    """
    Carga el inventario existente, lo fusiona con el nuevo 'inventario_nuevo', 
    y sobrescribe el archivo CSV con el resultado final.
    """
    inventario_actualizado = {}

    # 1. Leer el inventario existente si el archivo ya existe
    if os.path.exists(ruta) and os.path.getsize(ruta) > 0:
        with open(ruta, mode='r', newline='', encoding='utf-8') as archivo_existente:
            reader = csv.DictReader(archivo_existente)
            if reader.fieldnames == ENCABEZADO:
                for fila in reader:
                    inventario_actualizado[fila['nombre']] = fila 
            else:
                print("Advertencia: El archivo existente tiene un encabezado incorrecto. Se ignorará el contenido anterior.")

    # 2. Fusionar/Sobrescribir con el inventario nuevo que se pasa como argumento
    for producto in inventario_nuevo:
        nombre = producto["nombre"]
        inventario_actualizado[nombre] = {
            "nombre": nombre,
            "precio": producto["precio"],
            "cantidad": producto["cantidad"]
        }
    
    # 3. Convertir el diccionario de nuevo a una lista de diccionarios para escribirlo
    lista_final_inventario = list(inventario_actualizado.values())

    # 4. Escribir todo el inventario consolidado de nuevo al archivo (sobrescribiendo)
    with open(ruta, mode='w', newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=ENCABEZADO)
        writer.writeheader()
        writer.writerows(lista_final_inventario)
        
    print(f"\nInventario guardado y consolidado en: {ruta}")


# --- Función de Carga (Adaptada para evitar error NoneType) ---
def cargar_csv(ruta_a_cargar, inventario_principal):
    """
    Carga datos desde un archivo CSV (ruta_a_cargar), valida, 
    e interactúa con el usuario para fusionar o reemplazar el inventario_principal.
    """
    if not os.path.exists(ruta_a_cargar):
        print(f"\nError: Archivo '{ruta_a_cargar}' no encontrado.")
        return

    productos_cargados = []
    errores_conteo = 0

    # ... (Lógica de Carga y Validación, es la misma que ya tenías y funciona) ...
    try:
        with open(ruta_a_cargar, mode='r', newline='', encoding='utf-8') as archivo:
            reader = csv.reader(archivo)
            header = next(reader)
            if header != ENCABEZADO:
                print(f"Error: Encabezado inválido en {ruta_a_cargar}.")
                return
            for i, fila in enumerate(reader, start=2):
                if len(fila) != 3: errores_conteo += 1; continue
                nombre_str, precio_str, cantidad_str = fila
                try:
                    precio_float = float(precio_str)
                    cantidad_int = int(cantidad_str)
                    if precio_float >= 0 and cantidad_int >= 0:
                        productos_cargados.append({"nombre": nombre_str, "precio": precio_float, "cantidad": cantidad_int})
                    else: errores_conteo += 1
                except ValueError: errores_conteo += 1; continue
    except Exception as e:
        print(f"Error al leer el archivo {ruta_a_cargar}: {e}")
        return
    # ... (Fin Lógica de Carga) ...

    if not productos_cargados:
        print("No hay productos válidos para procesar en el archivo.")
        return

    while True:
        print(f"\n--- Resumen de Carga '{ruta_a_cargar}' ---")
        print(f"Productos válidos encontrados: {len(productos_cargados)}. Errores: {errores_conteo}")
        respuesta = input("¿Sobrescribir inventario actual con estos datos? (S/N): ").strip().lower()

        if respuesta == 's':
            print("Política: Reemplazo completo del inventario.")
            # Reemplazamos el contenido de la lista global
            inventario_principal[:] = productos_cargados
            guardar_csv(inventario_principal, RUTA_CSV) # Guardamos el resultado en el archivo principal
            break
        elif respuesta == 'n':
            print("Política: Fusión.")
            # Tu función guardar_csv ya hace la fusión si le pasas los nuevos productos
            guardar_csv(productos_cargados, RUTA_CSV)
            # Después de guardar, necesitamos recargar el inventario global para que esté sincronizado
            inventario_principal[:] = obtener_inventario_actualizado(RUTA_CSV) 
            break
        else:
            print("Respuesta no válida. Introduce 'S' o 'N'.")

def obtener_inventario_actualizado(ruta):
    """Función helper para leer el archivo y retornar una lista (para sincronizar global)."""
    if os.path.exists(ruta) and os.path.getsize(ruta) > 0:
        with open(ruta, mode='r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    return []


# --- Función Auxiliar para añadir por Consola (CORREGIDA) ---
def añadir_producto_consola():
    print("\n--- Añadir Producto por Consola ---")
    nombre = input("Nombre del producto: ")
    try:
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))
        
        # Creamos una lista con UN solo producto nuevo
        nuevo_producto_lista = [{"nombre": nombre, "precio": precio, "cantidad": cantidad}]

        # Llamamos a TU función guardar_csv. 
        # Ella internamente lee el archivo viejo, fusiona con el producto nuevo y reescribe.
        guardar_csv(nuevo_producto_lista, RUTA_CSV)

        # Sincronizamos la variable global con el archivo recién guardado
        global inventario_global
        inventario_global[:] = obtener_inventario_actualizado(RUTA_CSV)

    except ValueError:
        print("Error: El precio o la cantidad deben ser números válidos.")


# --- Flujo de Uso Principal del Programa ---
if __name__ == "__main__":
    print("Iniciando carga inicial del inventario principal...")
    
    # Inicializamos inventario_global leyendo el archivo principal
    inventario_global = obtener_inventario_actualizado(RUTA_CSV)
    
    print(f"Inventario actual en memoria: {len(inventario_global)} productos.")

    # Simulación de uso (menú simple)
    while True:
        # ... (menú omitido para brevedad, usa el del código anterior) ...
        opcion = input("Selecciona una opción (1=add, 2=load extra, 3=exit): ")

        if opcion == '1':
            añadir_producto_consola()
        elif opcion == '2':
            ruta_extra = input("Introduce la ruta del archivo extra a cargar: ")
            # Pasamos inventario_global para que la función lo modifique y sincronice
            cargar_csv(ruta_extra, inventario_global) 
        elif opcion == '3':
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida.")