from modulos.gestor_clientes import registrar_cliente, actualizar_cliente, consultar_clientes, buscar_cliente_detalle, eliminar_cliente


#menú princiapal.
def menu():
    while True:
        print("\n" + "=" * 30)
        print("\n    GESTIÓN DE CLIENTES    ")
        print("=" * 30)
        print("1. Registrar\n2. Consultar\n3. Ver Ficha (Tabla)\n4. Actualizar\n5. Eliminar\n6. Salir")
        print("=" * 30)
        
        opcion = input("Seleccione: ")
        
        if opcion == "1": 
            registrar_cliente()
        elif opcion == "2": 
            consultar_clientes()
        elif opcion == "3": 
            buscar_cliente_detalle() # Esta usa __str__ (la tabla)
        elif opcion == "4": 
            actualizar_cliente()
        elif opcion == "5": 
            eliminar_cliente()
        elif opcion == "6": 
            print("Saliendo del Sistema....")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")

            

