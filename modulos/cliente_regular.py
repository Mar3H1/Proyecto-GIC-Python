from .cliente import Cliente  # Importa la base usando punto relativo
from modulos.functions.helpers import imprimir_tabla

# Subclases para tipos de cliente específicos
class ClienteRegular(Cliente):
    def __init__(self, rut, nombre, email, telefono, direccion, ingresos):
        super().__init__(rut, nombre, email, telefono, direccion, "Regular")
        try:
            self.ingresos = float(ingresos)
        except ValueError:
            self.ingresos = 0.0  # Valor por defecto si falla la conversión
            print("Error: Ingresos debe ser un número")
        self.dato_extra = f"Ingresos: ${ingresos}"


# --- MÉTODO EXCLUSIVO ---
    def beneficio_exclusivo_regular(self):
        """Retorna el detalle del beneficio único para clientes regulares."""
        descuento = 10
        comercio = "Farmacias Ahumada, días lunes"
        return f"Beneficio: Descuento del {descuento}% en {comercio}."


    def mostrar_info(self):
        return super().mostrar_info() + f" - Ingresos: $ {self.ingresos} - {self.beneficio_exclusivo_regular()}"


    # Define cómo se ve el objeto al imprimirlo
    def __str__(self):
        headers = ["TIPO", "RUT", "NOMBRE", "EMAIL", "INGRESOS"]
        datos = {
            self.rut: {
                "TIPO": self.tipo,
                "RUT": self.rut,
                "NOMBRE": self.nombre,
                "EMAIL": self.email,
                "INGRESOS": f"${self.ingresos}"
            }
        }
        return imprimir_tabla(datos, headers=headers, formato="double_outline")


