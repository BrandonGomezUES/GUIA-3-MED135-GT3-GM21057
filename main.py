from services.sistema import SistemaUniversitario

def ejecutar_menu():
    sistema = SistemaUniversitario()
    
    while True:
        print("\n=== GESTIÓN DE SERVICIOS UNIVERSITARIOS ===")
        print("1. Registrar alumno en fila de espera (Cola)")
        print("2. Atender siguiente alumno (Cola => Lista/Pila)")
        print("3. Deshacer última atención (Pila)")
        print("4. Ver bitácora (Lista Enlazada)")
        print("5. Ver áreas disponibles (Árbol - Recursivo)")
        print("6. Salir")
        
        try:
            opc = input("Seleccione una opción: ").strip()
            if opc == "1":
                nom = input("Nombre del alumno: ").strip()
                sistema.registrar_alumno(nom)
                print(f"{nom} ha sido agregado a la cola")
            elif opc == "2":
                atendido = sistema.atender_alumno()
                if atendido:
                    print(f" Atendiendo a: {atendido}")
                else:
                    print("No hay alumnos esperando en la cola")
            elif opc == "3":
                recuperado = sistema.deshacer_atencion()
                if recuperado:
                    print(f"Acción revertida. {recuperado} regresó a la cola")
                else:
                    print("No hay acciones en el historial para deshacer")
            elif opc == "4":
                print("\n--- HISTORIAL DE BITÁCORA ---")
                elementos = sistema.bitacora.obtener_elementos()
                if not elementos:
                    print("Bitácora vacía")
                for el in elementos:
                    print(f" Atendido: {el}")
            elif opc == "5":
                print("\n--- ÁREAS DE ASESORÍA ---")
                categorias = sistema.arbol.obtener_inorder(sistema.arbol.raiz)
                for id_cat, nombre in categorias:
                    print(f"Código: {id_cat} - {nombre}")
            elif opc == "6":
                print("Saliendo del sistema de manera limpia.")
                break
            else:
                print("Opción no válida. Intente de nuevo.")
        except ValueError as ve:
            print(f"Error de validación: {ve}")
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    ejecutar_menu()