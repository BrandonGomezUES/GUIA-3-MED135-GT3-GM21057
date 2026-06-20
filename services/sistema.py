from core.estructuras import ColaAlumnos, PilaDeshacer, BitacoraListaEnlazada, ArbolCategorias

class SistemaUniversitario:
    """Servicios Universitarios"""
    def __init__(self):
        self.cola = ColaAlumnos()
        self.pila = PilaDeshacer()
        self.bitacora = BitacoraListaEnlazada()
        self.arbol = ArbolCategorias()
        self._cargar_categorias_por_defecto()

    def _cargar_categorias_por_defecto(self):
        self.arbol.insertar(2, "Asesoría de Programación Python")
        self.arbol.insertar(1, "Soporte de Redes")
        self.arbol.insertar(3, "Administración de Bases de Datos")

    def registrar_alumno(self, nombre):
        if not nombre.strip():
            raise ValueError("El nombre del alumno no puede estar vacío")
        self.cola.encolar(nombre)
        return True

    def atender_alumno(self):
        alumno = self.cola.desencolar()
        if alumno:
            self.bitacora.registrar(alumno)
            self.pila.apilar(alumno)
            return alumno
        return None

    def deshacer_atencion(self):
        alumno = self.pila.desapilar()
        if alumno:
            self.cola.encolar(alumno)
            return alumno
        return None