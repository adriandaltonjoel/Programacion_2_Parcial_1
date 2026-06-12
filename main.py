import json
import csv
import uuid
from datetime import datetime

# Configuración de constantes
ARCHIVO_JSON = "repuestos.json"
ARCHIVO_CSV = "repuestos.csv"
CATEGORIAS_VALIDAS = ["motor", "frenos", "suspension", "electricidad", "carroceria"]

def cargar_inventario():
    """Lee el archivo JSON. Si no existe, devuelve una lista vacía."""
    try:
        with open(ARCHIVO_JSON, 'r', encoding='utf-8') as archivo:
            return json.load(archivo)
    except (FileNotFoundError, json.JSONDecodeError):
        # Si el archivo no existe o está corrupto/vacío, empezamos con una lista vacía
        return []

def guardar_inventario(inventario):
    """Guarda el estado actual del inventario en el archivo JSON."""
    try:
        with open(ARCHIVO_JSON, 'w', encoding='utf-8') as archivo:
            json.dump(inventario, archivo, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Error al guardar los datos: {e}")

def solicitar_string(mensaje):
    """Solicita un texto y asegura que no esté vacío."""
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("Este campo es requerido. No puede quedar vacío.")

def solicitar_float_positivo(mensaje):
    """Valida que el ingreso sea un número flotante mayor a 0."""
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            print("El precio debe ser mayor a 0.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número decimal.")

def solicitar_int_no_negativo(mensaje):
    """Valida que el ingreso sea un entero mayor o igual a 0."""
    while True:
        try:
            valor = int(input(mensaje))
            if valor >= 0:
                return valor
            print("El stock no puede ser negativo.")
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")

def solicitar_categoria():
    """Muestra las categorías disponibles y fuerza a elegir una válida."""
    print("\nCategorías disponibles:", ", ".join(CATEGORIAS_VALIDAS))
    while True:
        cat = input("Ingrese la categoría: ").strip().lower()
        if cat in CATEGORIAS_VALIDAS:
            return cat
        print(f"Categoría inválida. Elija una de la lista: {CATEGORIAS_VALIDAS}")

def agregar_repuesto(inventario):
    print("\n--- AGREGAR NUEVO REPUESTO ---")
    nombre = solicitar_string("Nombre del repuesto: ")
    marca = solicitar_string("Marca: ")
    modelo_auto = solicitar_string("Modelo del automóvil: ")
    categoria = solicitar_categoria()
    precio = solicitar_float_positivo("Precio ($): ")
    stock = solicitar_int_no_negativo("Stock inicial: ")
    
    fecha_actual = datetime.now().isoformat()
    
    nuevo_repuesto = {
        "id": str(uuid.uuid4()),
        "nombre": nombre,
        "marca": marca,
        "modelo_auto": modelo_auto,
        "categoria": categoria,
        "precio": precio,
        "stock": stock,
        "fecha_ingreso": fecha_actual,
        "fecha_modificado": fecha_actual
    }
    
    inventario.append(nuevo_repuesto)
    guardar_inventario(inventario)
    print(f"\n¡Repuesto '{nombre}' agregado con éxito!")

def listar_repuestos(inventario):
    print("\n--- INVENTARIO DE REPUESTOS ---")
    if not inventario:
        print("El inventario está vacío.")
        return
        
    for r in inventario:
        print(f"ID: {r['id']}")
        print(f"Nombre: {r['nombre']} | Marca: {r['marca']} | Modelo: {r['modelo_auto']}")
        print(f"Categoría: {r['categoria']} | Precio: ${r['precio']:.2f} | Stock: {r['stock']}")
        print(f"Última Modificación: {r['fecha_modificado']}")
        print("-" * 50)

def buscar_repuesto(inventario):
    print("\n--- BUSCAR REPUESTO ---")
    busqueda = input("Ingrese nombre o marca a buscar: ").strip().lower()
    encontrados = []
    
    for r in inventario:
        if busqueda in r['nombre'].lower() or busqueda in r['marca'].lower():
            encontrados.append(r)
            
    if encontrados:
        print(f"\nSe encontraron {len(encontrados)} coincidencias:")
        listar_repuestos(encontrados)
    else:
        print("No se encontraron repuestos que coincidan con la búsqueda.")

def actualizar_repuesto(inventario):
    print("\n--- ACTUALIZAR PRECIO / STOCK ---")
    id_buscar = input("Ingrese el ID del repuesto a modificar: ").strip()
    
    for r in inventario:
        if r['id'] == id_buscar:
            print(f"\nRepuesto encontrado: {r['nombre']} ({r['marca']})")
            print(f"Precio actual: ${r['precio']} | Stock actual: {r['stock']}")
            
            # Pedimos los nuevos valores usando nuestras validaciones
            r['precio'] = solicitar_float_positivo("Nuevo precio ($): ")
            r['stock'] = solicitar_int_no_negativo("Nuevo stock: ")
            r['fecha_modificado'] = datetime.now().isoformat()
            
            guardar_inventario(inventario)
            print("\n¡Repuesto actualizado correctamente!")
            return
            
    print("No se encontró ningún repuesto con ese ID.")

def eliminar_repuesto(inventario):
    print("\n--- ELIMINAR REPUESTO ---")
    id_buscar = input("Ingrese el ID del repuesto a eliminar: ").strip()
    
    for r in inventario:
        if r['id'] == id_buscar:
            print(f"\n¿Está seguro que desea eliminar: {r['nombre']} - {r['marca']}?")
            confirmacion = input("Escriba 'SI' para confirmar: ").strip().upper()
            
            if confirmacion == "SI":
                inventario.remove(r)
                guardar_inventario(inventario)
                print("Repuesto eliminado con éxito.")
            else:
                print("Operación cancelada.")
            return
            
    print("No se encontró ningún repuesto con ese ID.")

def exportar_a_csv(inventario):
    print("\n--- EXPORTAR A CSV ---")
    if not inventario:
        print("No hay datos en el inventario para exportar.")
        return
        
    try:
        # Obtenemos los nombres de las columnas directamente de las llaves del primer elemento
        columnas = inventario[0].keys()
        
        with open(ARCHIVO_CSV, 'w', newline='', encoding='utf-8') as archivo_csv:
            escritor = csv.DictWriter(archivo_csv, fieldnames=columnas)
            escritor.writeheader()  # Escribe los encabezados
            escritor.writerows(inventario)  # Escribe todas las filas
            
        print(f"¡Reporte exportado exitosamente a '{ARCHIVO_CSV}'!")
    except Exception as e:
        print(f"Error al exportar el archivo CSV: {e}")

def menu_principal():
    # Inicializamos cargando los datos desde el JSON
    inventario = cargar_inventario()
    
    while True:
        print("\n========================================")
        print("   SISTEMA DE GESTIÓN DE REPUESTOS")
        print("========================================")
        print("1. Agregar repuesto")
        print("2. Listar repuestos")
        print("3. Buscar repuesto")
        print("4. Actualizar repuesto (Precio/Stock)")
        print("5. Eliminar repuesto")
        print("6. Exportar reporte a CSV")
        print("7. Salir")
        print("========================================")
        
        opcion = input("Seleccione una opción (1-7): ").strip()
        
        if opcion == "1":
            agregar_repuesto(inventario)
        elif opcion == "2":
            listar_repuestos(inventario)
        elif opcion == "3":
            buscar_repuesto(inventario)
        elif opcion == "4":
            actualizar_repuesto(inventario)
        elif opcion == "5":
            eliminar_repuesto(inventario)
        elif opcion == "6":
            exportar_a_csv(inventario)
        elif opcion == "7":
            print("\n¡Gracias por utilizar el sistema! Cambios guardados. Saliendo...")
            break
        else:
            print("Opción inválida. Por favor, elija un número del 1 al 7.")

# Punto de entrada del programa
if __name__ == "__main__":
    menu_principal()

