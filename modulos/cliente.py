# Definición de Clases con Polimorfismo
class Cliente:
    def __init__(self, rut, nombre, email, telefono, direccion, tipo):
        self.rut = rut
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.direccion = direccion
        self.tipo = tipo

# --- GETTER Y SETTER DE RUT ---
    @property
    def rut(self):
        return self._rut

    @rut.setter
    def rut(self, nuevo_rut):
        if "-" in nuevo_rut:
            self._rut = nuevo_rut
        else:
            print("Advertencia: El RUT debe incluir guion. Se guardará como pendiente.")
            self._rut = "0-0"

    # --- GETTER Y SETTER DE NOMBRE ---
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        if len(nuevo_nombre) >= 3:
            self._nombre = nuevo_nombre.title() # Guarda con la primera letra en mayúscula
        else:
            print("Error: Nombre demasiado corto.")
            self._nombre = "S/N"

    # --- GETTER Y SETTER DE EMAIL ---
    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, nuevo_email):
        if "@" in nuevo_email:
            self._email = nuevo_email
        else:
            print("Error: Email no válido.")
            self._email = "correo@ejemplo.com"



    def mostrar_info(self):
        return f"[{self.tipo}] |RUT: {self.rut}| Nombre: {self.nombre} | Email: {self.email}| Teléfono: {self.telefono} | Dirección: {self.direccion}"


