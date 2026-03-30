from .cliente import Cliente  # Importa la base usando punto relativo
from modulos.functions.helpers import imprimir_tabla


# Subclases para tipos de cliente específicos
class ClientePremium(Cliente):
    def __init__(self, rut, nombre, email, telefono, direccion, profesion):
        super().__init__(rut, nombre, email, telefono, direccion, "Premium")
        self.profesion = profesion
        self.dato_extra = f"Profesión: ${profesion}"
    

# --- MÉTODO EXCLUSIVO ---
    def beneficio_exclusivo_premium(self):
        """Retorna el detalle del beneficio único para clientes regulares."""
        descuento = 25
        comercio = "Farmacias Ahumada, días lunes"
        return f"Beneficio: Descuento del {descuento}% en {comercio}."


    def mostrar_info(self):
        return super().mostrar_info() + f" - Profesión: $ {self.profesion} - {self.beneficio_exclusivo_premium()}"



    # Define cómo se ve el objeto al imprimirlo
    def __str__(self):
        headers = ["TIPO", "RUT", "NOMBRE", "EMAIL", "PROFESIÓN"]
        datos = {
            self.rut: {
                "TIPO": self.tipo,
                "RUT": self.rut,
                "NOMBRE": self.nombre,
                "EMAIL": self.email,
                "PROFESIÓN": self.profesion
            }
        }
        return imprimir_tabla(datos, headers=headers, formato="double_outline")



