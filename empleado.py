class Empleado:
    # Constructor: se ejecuta automáticamente cuando creás un empleado nuevo
    def __init__(self, nombre, legajo, cargo, salario):
        self.nombre = nombre
        self.legajo = legajo
        self.cargo = cargo
        self.salario = salario
            # Método para mostrar los datos del empleado
    def mostrar_datos(self):
        print("=== Datos del Empleado ===")
        print(f"Nombre: {self.nombre}")
        print(f"Legajo: {self.legajo}")
        print(f"Cargo: {self.cargo}")
        print(f"Salario: ${self.salario}")
        print("==========================")
    
    # Método para actualizar el salario
    def actualizar_salario(self, nuevo_salario):
        self.salario = nuevo_salario
        print(f"Salario actualizado a: ${self.salario}")

        # Crear empleados
empleado1 = Empleado("María López", 1001, "Analista", 120000)
empleado2 = Empleado("Carlos Ruiz", 1002, "Gerente", 180000)

# Mostrar datos del empleado 1
empleado1.mostrar_datos()

# Actualizar salario del empleado 1
empleado1.actualizar_salario(135000)

# Mostrar datos actualizados
empleado1.mostrar_datos()

# Mostrar datos del empleado 2
empleado2.mostrar_datos()