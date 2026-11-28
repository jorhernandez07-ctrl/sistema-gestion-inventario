
import sqlite3

# ==========================================
# 1. CONEXIÓN Y CREACIÓN DE LA BASE DE DATOS
# ==========================================

def conectar_db():
    """Establece la conexión con la base de datos."""
    return sqlite3.connect("inventario.db")


def crear_tabla():
    """Crea la tabla productos si todavía no existe."""
    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)

    conexion.commit()
    conexion.close()


# ==========================================
# 2. REGISTRAR NUEVOS PRODUCTOS
# ==========================================

def registrar_producto():
    """Permite registrar un nuevo producto."""

    print("\n===== REGISTRAR PRODUCTO =====")

    try:
        nombre = input("Nombre del producto: ").strip()

        if not nombre:
            print("Error: El nombre no puede estar vacío.")
            return

        descripcion = input("Descripción: ").strip()

        cantidad = int(input("Cantidad disponible: "))

        if cantidad < 0:
            print("Error: La cantidad no puede ser negativa.")
            return

        precio = float(input("Precio del producto: "))

        if precio < 0:
            print("Error: El precio no puede ser negativo.")
            return

        categoria = input("Categoría: ").strip()

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO productos
            (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))

        conexion.commit()
        conexion.close()

        print("\n¡Producto registrado correctamente!")

    except ValueError:
        print("\nError: Debes ingresar valores numéricos válidos.")

    except sqlite3.Error as error:
        print(f"\nError en la base de datos: {error}")


# ==========================================
# 3. VISUALIZAR TODOS LOS PRODUCTOS
# ==========================================

def visualizar_productos():
    """Muestra todos los productos registrados."""

    print("\n===== LISTA DE PRODUCTOS =====")

    conexion = conectar_db()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()

    conexion.close()

    if not productos:
        print("No hay productos registrados.")
        return

    for producto in productos:
        print("-" * 45)
        print(f"ID: {producto[0]}")
        print(f"Nombre: {producto[1]}")
        print(f"Descripción: {producto[2]}")
        print(f"Cantidad: {producto[3]}")
        print(f"Precio: ${producto[4]:.2f}")
        print(f"Categoría: {producto[5]}")

    print("-" * 45)


# ==========================================
# 4. BUSCAR PRODUCTO POR ID
# ==========================================

def buscar_producto():
    """Busca un producto utilizando su identificador."""

    print("\n===== BUSCAR PRODUCTO =====")

    try:
        id_producto = int(input("Ingrese el ID del producto: "))

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT * FROM productos WHERE id = ?",
            (id_producto,)
        )

        producto = cursor.fetchone()
        conexion.close()

        if producto:
            print("\nProducto encontrado:")
            print(f"ID: {producto[0]}")
            print(f"Nombre: {producto[1]}")
            print(f"Descripción: {producto[2]}")
            print(f"Cantidad: {producto[3]}")
            print(f"Precio: ${producto[4]:.2f}")
            print(f"Categoría: {producto[5]}")
        else:
            print("No se encontró ningún producto con ese ID.")

    except ValueError:
        print("Error: Debes ingresar un ID numérico.")

    except sqlite3.Error as error:
        print(f"Error en la base de datos: {error}")


# ==========================================
# 5. ACTUALIZAR PRODUCTO
# ==========================================

def actualizar_producto():
    """Modifica los datos de un producto mediante su ID."""

    print("\n===== ACTUALIZAR PRODUCTO =====")

    try:
        id_producto = int(input("Ingrese el ID del producto: "))

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT * FROM productos WHERE id = ?",
            (id_producto,)
        )

        producto = cursor.fetchone()

        if not producto:
            print("No existe un producto con ese ID.")
            conexion.close()
            return

        print("\nIngrese los nuevos datos:")
        print("(Presione ENTER para conservar el valor actual)")

        nombre = input(f"Nombre [{producto[1]}]: ").strip()
        descripcion = input(
            f"Descripción [{producto[2]}]: "
        ).strip()
        cantidad = input(f"Cantidad [{producto[3]}]: ").strip()
        precio = input(f"Precio [{producto[4]}]: ").strip()
        categoria = input(
            f"Categoría [{producto[5]}]: "
        ).strip()

        # Conservar los valores anteriores si no se ingresan nuevos datos.
        nombre = nombre if nombre else producto[1]
        descripcion = descripcion if descripcion else producto[2]
        categoria = categoria if categoria else producto[5]

        cantidad = int(cantidad) if cantidad else producto[3]
        precio = float(precio) if precio else producto[4]

        if not nombre:
            print("Error: El nombre no puede estar vacío.")
            conexion.close()
            return

        if cantidad < 0 or precio < 0:
            print("Error: La cantidad y el precio no pueden ser negativos.")
            conexion.close()
            return

        cursor.execute("""
            UPDATE productos
            SET nombre = ?,
                descripcion = ?,
                cantidad = ?,
                precio = ?,
                categoria = ?
            WHERE id = ?
        """, (
            nombre,
            descripcion,
            cantidad,
            precio,
            categoria,
            id_producto
        ))

        conexion.commit()
        conexion.close()

        print("\n¡Producto actualizado correctamente!")

    except ValueError:
        print("Error: Ingresa valores numéricos válidos.")

    except sqlite3.Error as error:
        print(f"Error en la base de datos: {error}")


# ==========================================
# 6. ELIMINAR PRODUCTO
# ==========================================

def eliminar_producto():
    """Elimina un producto utilizando su ID."""

    print("\n===== ELIMINAR PRODUCTO =====")

    try:
        id_producto = int(input("Ingrese el ID del producto: "))

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute(
            "SELECT nombre FROM productos WHERE id = ?",
            (id_producto,)
        )

        producto = cursor.fetchone()

        if producto:
            confirmacion = input(
                f"¿Desea eliminar '{producto[0]}'? (s/n): "
            ).lower().strip()

            if confirmacion == "s":
                cursor.execute(
                    "DELETE FROM productos WHERE id = ?",
                    (id_producto,)
                )

                conexion.commit()
                print("\n¡Producto eliminado correctamente!")
            else:
                print("\nEliminación cancelada.")
        else:
            print("\nNo se encontró ningún producto con ese ID.")

        conexion.close()

    except ValueError:
        print("Error: Debes ingresar un ID numérico.")

    except sqlite3.Error as error:
        print(f"Error en la base de datos: {error}")


# ==========================================
# 7. REPORTE DE PRODUCTOS CON BAJO STOCK
# ==========================================

def reporte_bajo_stock():
    """Muestra los productos con cantidad igual o inferior al límite."""

    print("\n===== REPORTE DE BAJO STOCK =====")

    try:
        limite = int(input("Ingrese el límite de existencias: "))

        if limite < 0:
            print("Error: El límite no puede ser negativo.")
            return

        conexion = conectar_db()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT * FROM productos
            WHERE cantidad <= ?
            ORDER BY cantidad ASC
        """, (limite,))

        productos = cursor.fetchall()
        conexion.close()

        if productos:
            print(f"\nProductos con {limite} unidades o menos:")

            for producto in productos:
                print("-" * 45)
                print(f"ID: {producto[0]}")
                print(f"Nombre: {producto[1]}")
                print(f"Cantidad disponible: {producto[3]}")
                print(f"Precio: ${producto[4]:.2f}")
                print(f"Categoría: {producto[5]}")

            print("-" * 45)
        else:
            print("No hay productos que cumplan con ese límite.")

    except ValueError:
        print("Error: Debes ingresar un número entero.")

    except sqlite3.Error as error:
        print(f"Error en la base de datos: {error}")


# ==========================================
# 8. MENÚ PRINCIPAL
# ==========================================

def menu_principal():
    """Muestra el menú y permite seleccionar las operaciones."""

    while True:

        print("\n")
        print("=" * 45)
        print("       SISTEMA DE GESTIÓN DE INVENTARIO")
        print("=" * 45)
        print("1. Registrar nuevo producto")
        print("2. Visualizar todos los productos")
        print("3. Buscar producto por ID")
        print("4. Actualizar producto")
        print("5. Eliminar producto")
        print("6. Reporte de productos con bajo stock")
        print("7. Salir")
        print("=" * 45)

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            registrar_producto()

        elif opcion == "2":
            visualizar_productos()

        elif opcion == "3":
            buscar_producto()

        elif opcion == "4":
            actualizar_producto()

        elif opcion == "5":
            eliminar_producto()

        elif opcion == "6":
            reporte_bajo_stock()

        elif opcion == "7":
            print("\nGracias por utilizar el sistema de inventario.")
            print("¡Hasta pronto!")
            break

        else:
            print("\nOpción inválida. Intente nuevamente.")


# ==========================================
# 9. EJECUCIÓN DEL PROGRAMA
# ==========================================

if __name__ == "__main__":

    # Crear la base de datos y la tabla al iniciar el programa.
    crear_tabla()

    # Iniciar el menú principal.
    menu_principal()
