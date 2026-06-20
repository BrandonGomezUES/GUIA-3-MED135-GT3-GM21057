class NodoLista:
    """Nodo para la Lista Enlazada"""
    def __init__(self, alumno):
        self.alumno = alumno
        self.siguiente = None

class NodoArbol:
    """Nodo para el Árbol Binario de Búsqueda"""
    def __init__(self, id_cat, nombre):
        self.id = id_cat
        self.nombre = nombre
        self.izquierdo = None
        self.derecho = None

class ColaAlumnos:
    """Estructura FIFO para la fila de espera"""
    def __init__(self):
        self.items = []
    
    def encolar(self, alumno):
        self.items.append(alumno)
    
    def desencolar(self):
        return self.items.pop(0) if not self.esta_vacia() else None
    
    def esta_vacia(self):
        return len(self.items) == 0

class PilaDeshacer:
    """Estructura LIFO para revertir acciones"""
    def __init__(self):
        self.items = []
    
    def apilar(self, alumno):
        self.items.append(alumno)
    
    def desapilar(self):
        return self.items.pop() if not self.esta_vacia() else None
    
    def esta_vacia(self):
        return len(self.items) == 0

class BitacoraListaEnlazada:
    """Lista enlazada simple para el registro histórico"""
    def __init__(self):
        self.cabeza = None
    
    def registrar(self, alumno):
        nuevo = NodoLista(alumno)
        if not self.cabeza:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo
            
    def obtener_elementos(self):
        """Devuelve una lista nativa con los elementos"""
        elementos = []
        actual = self.cabeza
        while actual:
            elementos.append(actual.alumno)
            actual = actual.siguiente
        return elementos

class ArbolCategorias:
    """Árbol Binario de Búsqueda con operaciones recursivas"""
    def __init__(self):
        self.raiz = None
        
    def insertar(self, id_cat, nombre):
        if not self.raiz:
            self.raiz = NodoArbol(id_cat, nombre)
        else:
            self._insertar_recursivo(self.raiz, id_cat, nombre)
            
    def _insertar_recursivo(self, nodo, id_cat, nombre):
        if id_cat < nodo.id:
            if not nodo.izquierdo: 
                nodo.izquierdo = NodoArbol(id_cat, nombre)
            else: 
                self._insertar_recursivo(nodo.izquierdo, id_cat, nombre)
        else:
            if not nodo.derecho: 
                nodo.derecho = NodoArbol(id_cat, nombre)
            else: 
                self._insertar_recursivo(nodo.derecho, id_cat, nombre)
                
    def obtener_inorder(self, nodo, lista_acumuladora=None):
        """Recorrido recursivo Inorder que retorna los datos ordenados"""
        if lista_acumuladora is None:
            lista_acumuladora = []
        if nodo:
            self.obtener_inorder(nodo.izquierdo, lista_acumuladora)
            lista_acumuladora.append((nodo.id, nodo.nombre))
            self.obtener_inorder(nodo.derecho, lista_acumuladora)
        return lista_acumuladora