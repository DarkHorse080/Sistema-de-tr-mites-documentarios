from consulta import consultar_tramite
from formulario_trámite import Formulario_Unico_de_Trámite
from registro import Registrar_Tramite
from operaciones import mostrar_todos_los_tramites
from reportes import generar_reporte
from cambio_estado import cambiar_estado
from exportacion import exportar_csv
from ordenamiento import ordenar
from eliminar import eliminar_tramite
"""
Módulo Principal:
- Muestra el menú con 9 opciones usando match-case.
- Conecta e integra todos los módulos desarrollados.
"""
def mostrar_menu():
    """
    Propósito: Imprime en pantalla las opciones del menú principal de la Mesa de Partes.
    Parámetros: Ninguno.
    Retorna: Muestra las opciones en la consola.
    Condiciones: Ninguna.
    """
    print("\n" + "="*45)
    print("  MESA DE PARTES DIGITAL - I.E. 1.4.8")
    print("="*45)
    print("1. Registrar nuevo trámite")
    print("2. Consultar trámite (Código / DNI / RUC)")
    print("3. Ordenar trámites")
    print("4. Mostrar todos los trámites")
    print("5. Generar reporte de solicitantes")
    print("6. Cambiar estado del trámite")
    print("7. Exportar a CSV")
    print("8. Eliminar trámite")
    print("9. Salir")
    print("="*45)

def main():
    """
    Propósito: Ejecuta el bucle principal del sistema gestionando la opción elegida por el usuario.
    Parámetros: Ninguno.
    Retorna: No retorna valores, opera de forma interactiva en la consola.
    Condiciones: Si el usuario selecciona '9', rompe el bucle y finaliza el programa; si ingresa una
    opción inválida, muestra un mensaje de error.
    """
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-9): ").strip()

        match opcion:
            case "1":
                print("\n[Módulo de Registro]")
                Registrar_Tramite(Formulario_Unico_de_Trámite())
            case "2":
                print("\n[Módulo de Consulta]")
                consultar_tramite()
            case "3":
                print("\n[Módulo de Ordenamiento]")
                ordenar()
            case "4":
                print("\n[Módulo de Listado]")
                mostrar_todos_los_tramites()
            case "5":
                print("\n[Módulo de Reportes]")
                generar_reporte()
            case "6":
                print("\n[Módulo de Cambio de Estado]")
                cambiar_estado()
            case "7":
                print("\n[Módulo de Exportación a CSV]")
                exportar_csv()
            case "8":
                print("\n[Módulo de Eliminación]")
                eliminar_tramite()
            case "9":
                print("\n¡Saliendo del sistema Mesa de Partes Digital!")
                break
            case _:
                print("\nOpción no válida. Ingrese un número entre 1 y 8.")

if __name__ == "__main__":
    main()