import unittest
from services.sistema import SistemaUniversitario

class TestSistemaUniversitario(unittest.TestCase):

    def setUp(self):
        """Se ejecuta antes de cada caso de prueba para limpiar el entorno"""
        self.sistema = SistemaUniversitario()

    def test_registrar_y_atender_alumno(self):
        """Prueba que el flujo FIFO de la cola y el registro en bitácora funcionen"""
        self.sistema.registrar_alumno("Carlos")
        self.sistema.registrar_alumno("Ana")
        
        # El primero en registrarse debe ser el primero en atenderse (Cola FIFO)
        primer_atendido = self.sistema.atender_alumno()
        self.assertEqual(primer_atendido, "Carlos")
        
        # Debe haberse guardado en la Bitácora (Lista Enlazada)
        self.assertIn("Carlos", self.sistema.bitacora.obtener_elementos())

    def test_deshacer_atencion(self):
        """Prueba que la pila (LIFO) regrese correctamente al alumno a la cola"""
        self.sistema.registrar_alumno("Carlos")
        self.sistema.atender_alumno()
        
        # Deshacemos la última acción
        revertido = self.sistema.deshacer_atencion()
        self.assertEqual(revertido, "Carlos")
        
        # Al revertirse, debe estar de nuevo listo en la cola
        self.assertFalse(self.sistema.cola.esta_vacia())

    def test_error_nombre_vacio(self):
        """Manejo de errores: comprobar que el sistema rechaza nombres inválidos"""
        with self.assertRaises(ValueError):
            self.sistema.registrar_alumno("   ")

    def test_recorrido_recursivo_arbol(self):
        """Verifica que el árbol ordene correctamente las categorías de forma recursiva"""
        categorias = self.sistema.arbol.obtener_inorder(self.sistema.arbol.raiz)
        
        # Verificamos que estén ordenados por ID ascendentemente (1, 2, 3)
        self.assertEqual(categorias[0][0], 1)
        self.assertEqual(categorias[1][0], 2)
        self.assertEqual(categorias[2][0], 3)

if __name__ == "__main__":
    unittest.main()