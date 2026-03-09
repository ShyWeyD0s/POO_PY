class Lista:
    def __init__(self, data=None):
        self._data = data if data is not None else []

    def get_list(self):
        return self._data

    def llenar_lista(self):
        while True:
            opcion = int(input("1 para agregar datos, 2 para detener: "))
            if opcion == 1:
                valor = int(input("Introduce un número: "))
                self._data.append(valor)
            elif opcion == 2:
                break
            else:
                print("Opción no válida")

    def eliminar_datos(self):
        if not self._data:
            print("La lista está vacía.")
            return

        print("Datos actuales:", self._data)
        i = int(input("¿En qué posición se encuentra el dato a eliminar? "))

        # Verifica si el índice es válido
        if 0 <= i < len(self._data):
            eliminado = self._data.pop(i)
            print(f"El dato '{eliminado}' ha sido eliminado.")
        else:
            print("Error: Posición fuera de rango.")



class Empleado:
    def __init__(self, nombre = "NA", numeroEmpleado = 0):
        self.nombre = nombre
        self.numeroEmpleado = numeroEmpleado

    def leer_datos(self):
        self.numeroEmpleado = int(input("Ingrese el numero del empleado: "))
        self.nombre = input("Ingrese nombre de empleado: ")


    def get_empleados(self):
        return f"Nombre: {self.nombre}, ID: {self.numeroEmpleado}"



