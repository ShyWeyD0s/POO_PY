
from Clases import Lista, Empleado



l1 = Lista()

# Llamamos a los metodos
l1.llenar_lista()
print("\nLista final:", l1.get_list())

# Logica de eliminación
try:
    remv = int(input("\n1 para remover dato, 0 para terminar: "))
    if remv == 1:
        l1.eliminar_datos()
        print("Lista resultante:", l1.get_list())
    else:
        print("Fin del programa.")
except ValueError:
    print("Opción inválida. Cerrando.")


empleado1 = Empleado()
empleado2 = Empleado()

empleado1.leer_datos()
empleado2.leer_datos()

print(f"Lista de empleados: \n{empleado1.get_empleados()}\n{empleado2.get_empleados()}")
