from .cliente import Cliente  # Importa la base usando punto relativo
from modulos.functions.helpers import imprimir_tabla



# Subclases para tipos de cliente específicos
class ClienteCorporativo(Cliente):
    def __init__(self, rut, nombre, email, telefono, direccion, inversiones):
        super().__init__(rut, nombre, email, telefono, direccion, "Corporativo")
        self.inversiones = inversiones
        self.dato_extra = f"Inversiones: {inversiones}"

 
# --- MÉTODO EXCLUSIVO ---
    def beneficio_exclusivo_corporativo(self):
        """Retorna el detalle del beneficio único para clientes regulares."""
        descuento = 30
        comercio = "Farmacias Ahumadas, días Lunes y Jueves"
        return f"Beneficio: Descuento del {descuento}% en {comercio}."


    def mostrar_info(self):
        return super().mostrar_info() + f" - Inversiones: $ {self.inversiones} - {self.beneficio_exclusivo_corporativo()}"

    def __str__(self):
        headers = ["TIPO", "RUT", "NOMBRE", "EMAIL", "INVERSIONES"]
        datos = {
            self.rut: {
                "TIPO": self.tipo,
                "RUT": self.rut,
                "NOMBRE": self.nombre,
                "EMAIL": self.email,
                "INVERSIONES": self.inversiones
            }
        }
        return imprimir_tabla(datos, headers=headers, formato="double_outline")
    
