
from pathlib import Path
from operaciones import obtener_todos_los_tramites, convertir_a_texto


def eliminar_tramite():
    try:
        # Obtener la ubicación de la carpeta del proyecto
        carpeta = Path(__file__).resolve().parent
        ruta = carpeta / "Trámites.txt"

        # Obtener todos los trámites registrados
        tramites = obtener_todos_los_tramites()

        # Verificar si existen trámites registrados
        if not tramites:
            print("\n================================")
            print("     NO HAY TRÁMITES REGISTRADOS")
            print("================================")
            return

        print("\n================================")
        print("       ELIMINAR TRÁMITE")
        print("================================")

        # Solicitar el código del trámite
        codigo = input("\nIngrese el código del trámite: ").strip()

        # Validar que el código no esté vacío
        if not codigo:
            print("\nError: Debe ingresar un código válido.")
            return

        encontrado = False
        tramite_encontrado = None
        nuevos_tramites = []

        # Buscar el trámite por su código
        for tramite in tramites:
            if tramite[0].strip() == codigo:
                encontrado = True
                tramite_encontrado = tramite
            else:
                nuevos_tramites.append(tramite)

        # Verificar si se encontró el trámite
        if encontrado:

            print("\n================================")
            print("       TRÁMITE ENCONTRADO")
            print("================================")

            # Mostrar los datos del trámite
            for i, dato in enumerate(tramite_encontrado):
                print(f"Campo {i + 1}: {dato}")

            print("\n================================")
            print("       CONFIRMAR ELIMINACIÓN")
            print("================================")

            confirmar = input(
                "\n¿Desea eliminar este trámite? (S/N): "
            ).strip().upper()

            # Confirmar la eliminación
            if confirmar == "S":

                with open(ruta, "w", encoding="utf-8") as archivo:

                    # Guardar nuevamente los trámites restantes
                    for tramite in nuevos_tramites:
                        archivo.write(
                            convertir_a_texto(tramite) + "\n"
                        )

                print("\n¡TRÁMITE ELIMINADO CORRECTAMENTE!")
                print(f"Código eliminado: {codigo}")
                print(
                    f"Trámites restantes: {len(nuevos_tramites)}"
                )

            elif confirmar == "N":
                print("\nSe canceló la eliminación del trámite.")

            else:
                print("\nOpción inválida. Eliminación cancelada.")

        else:
            print("\nNo se encontró ningún trámite con ese código.")
            print("Verifique el código e inténtelo nuevamente.")

    except FileNotFoundError:
        print("\nError: No se encontró el archivo Trámites.txt.")

    except PermissionError:
        print("\nError: No tiene permisos para modificar el archivo.")

    except Exception as e:
        print(f"\nOcurrió un error inesperado: {e}")
