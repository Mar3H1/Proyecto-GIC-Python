def consultar_clientes():
    if not clientes:
        print("No hay clientes registrados.")
        return
    for c in clientes.values():
        print(c.mostrar_info()) # Polimorfismo en acción