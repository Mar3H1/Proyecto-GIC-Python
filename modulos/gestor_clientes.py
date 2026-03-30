from modulos.cliente_regular import ClienteRegular
from modulos.cliente_premium import ClientePremium
from modulos.cliente_corporativo import ClienteCorporativo

  
# Diccionario para almacenar clientes (CRUD)
clientes = {}

def registrar_cliente():
    print("\n--- INICIO DE REGISTRO ---")

    # 1. Validar RUT (No vacío, con guion y que no exista)
    while True:
        rut = input("RUT (ej: 12345678-9): ").strip()
        if not rut or "-" not in rut:
            print("⚠️ ERROR: El RUT es obligatorio y debe incluir guion.")
            continue
        if rut in clientes:
            print(f"⚠️ ERROR: El cliente con RUT {rut} ya existe.")
            continue
        break 

    # 2. Validar Nombre (Mínimo 3 caracteres)
    while True:
        nombre = input("Nombre: ").strip()
        if len(nombre) < 10:
            print("⚠️ ERROR: El nombre debe tener al menos 3 caracteres.")
            continue
        break

    # 3. Validar Email (Debe contener @)
    while True:
        email = input("Email: ").strip()
        if "@" not in email:
            print("⚠️ ERROR: Ingrese un email válido (ej: nombre@correo.com).")
            continue
        break

    # Datos opcionales (pueden ser simples inputs o también validados)
    telefono = input("Teléfono: ").strip()
    direccion = input("Dirección: ").strip()

    # 4. Selección de Tipo con insistencia
    while True:
        print("\nSeleccione Tipo: 1. Regular | 2. Premium | 3. Corporativo")
        tipo_op = input("Opción: ").strip()

        if tipo_op == "1":
            # Validar que ingresos sea un número real
            while True:
                ingresos_raw = input("Ingresos: $").strip()
                try:
                    ingresos = float(ingresos_raw)
                    if ingresos < 0: raise ValueError
                    break
                except ValueError:
                    print("⚠️ ERROR: Ingrese un monto numérico válido (mayor a 0).")
            
            clientes[rut] = ClienteRegular(rut, nombre, email, telefono, direccion, ingresos)
            break # Rompe el bucle de selección de tipo

        elif tipo_op == "2":
            while True:
                profesion = input("Profesión: ").strip()
                if not profesion:
                    print("⚠️ ERROR: La profesión es obligatoria para clientes Premium.")
                    continue
                break
            clientes[rut] = ClientePremium(rut, nombre, email, telefono, direccion, profesion)
            break

        elif tipo_op == "3":
            while True:
                inversiones = input("Inversiones en: ").strip()
                if not inversiones:
                    print("⚠️ ERROR: Debe especificar el área de inversiones.")
                    continue
                break
            clientes[rut] = ClienteCorporativo(rut, nombre, email, telefono, direccion, inversiones)
            break

        else:
            print("⚠️ ERROR: Opción no válida. Elija 1, 2 o 3.")

    print(f"\n✅ Cliente '{nombre}' registrado con éxito.")




def consultar_clientes():
    if not clientes:
        print("No hay clientes registrados.")
        return
    for c in clientes.values():
        print(c.mostrar_info()) # Polimorfismo en acción


def buscar_cliente_detalle():
    rut = input("Ingrese el RUT del cliente que desea ver: ")
    if rut in clientes:
        # Al imprimir el objeto directamente, Python llama al método __str__
        print("\n--- FICHA DEL CLIENTE ---")
        print(clientes[rut]) 
    else:
        print("Error: Cliente no encontrado.")



def actualizar_cliente():
    rut = input("RUT del cliente a actualizar: ")
    if rut in clientes:
        nuevo_nombre = input(f"Nuevo nombre ({clientes[rut].nombre}): ")
        clientes[rut].nombre = nuevo_nombre
        print("Cliente actualizado.")
    else:
        print("Cliente no encontrado.")

def eliminar_cliente():
    rut = input("RUT del cliente a eliminar: ")
    if rut in clientes:
        del clientes[rut]
        print("Cliente eliminado.")
    else:
        print("Cliente no encontrado.")








