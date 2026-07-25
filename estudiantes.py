class Estudiante:
    """Representa a un estudiante y sus calificaciones."""
    
    MAX_NOTA = 10.0
    MIN_NOTA = 0.0

    def __init__(self, nombre: str, nota1: float, nota2: float, nota3: float):
        self.validar_nombre(nombre)
        self.validar_nota(nota1)
        self.validar_nota(nota2)
        self.validar_nota(nota3)
        
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.suma = self.calcular_suma()
        self.estado = self.determinar_estado()

    @staticmethod
    def validar_nombre(nombre: str):
        if not nombre or not nombre.strip():
            raise ValueError("Nombre incorrecto")

    @classmethod
    def validar_nota(cls, nota: float):
        if nota < cls.MIN_NOTA or nota > cls.MAX_NOTA:
            raise ValueError("Nota incorrecta")

    def calcular_suma(self) -> float:
        return self.nota1 + self.nota2 + self.nota3

    def determinar_estado(self) -> str:
        if self.suma >= 24:
            return "APROBADO"
        return "REPROBADO"


class SistemaRegistro:
    """Gestiona la colección de estudiantes."""

    def __init__(self):
        self.estudiantes = []

    def registrar_estudiante(self, nombre: str, n1: float, n2: float, n3: float):
        nuevo_estudiante = Estudiante(nombre, n1, n2, n3)
        self.estudiantes.append(nuevo_estudiante)
        print("Estudiante registrado")

    def listar_estudiantes(self):
        if not self.estudiantes:
            print("No existen estudiantes")
            return
        
        print("LISTA DE ESTUDIANTES")
        for e in self.estudiantes:
            print(e.nombre, e.nota1, e.nota2, e.nota3, e.suma, e.estado)

    def buscar_estudiante(self, nombre: str):
        for e in self.estudiantes:
            if e.nombre == nombre:
                print(e.nombre, e.nota1, e.nota2, e.nota3, e.suma, e.estado)
                return e
        print("Estudiante no encontrado")
        return None


# Bloque de ejecución principal
if __name__ == "__main__":
    sistema = SistemaRegistro()
    sistema.registrar_estudiante("Ana", 8, 8, 8)
    sistema.registrar_estudiante("Luis", 6, 6, 6)
    sistema.registrar_estudiante("Carlos", 10, 9, 8)
    sistema.listar_estudiantes()
    sistema.buscar_estudiante("Ana")