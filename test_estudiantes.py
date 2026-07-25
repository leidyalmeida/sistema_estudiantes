import pytest
from estudiantes import Estudiante, SistemaRegistro


def test_creacion_estudiante_valido():
    est = Estudiante("Maria", 9, 9, 9)
    assert est.nombre == "Maria"
    assert est.suma == 27
    assert est.estado == "APROBADO"


def test_nombre_incorrecto():
    with pytest.raises(ValueError, match="Nombre incorrecto"):
        Estudiante("", 8, 8, 8)


@pytest.mark.parametrize("nota_invalida", [-1, 11])
def test_notas_incorrectas(nota_invalida):
    with pytest.raises(ValueError, match="Nota incorrecta"):
        Estudiante("Pedro", nota_invalida, 8, 8)


def test_estado_reprobado():
    est = Estudiante("Juan", 5, 5, 5)  # Suma 15 (< 18)
    assert est.estado == "REPROBADO"


def test_sistema_registro_y_busqueda():
    sistema = SistemaRegistro()
    sistema.registrar_estudiante("Sofia", 10, 10, 5)  # Suma 25 (APROBADO)
    
    # Buscar estudiante existente
    encontrado = sistema.buscar_estudiante("Sofia")
    assert encontrado is not None
    assert encontrado.estado == "APROBADO"

    # Buscar estudiante inexistente
    inexistente = sistema.buscar_estudiante("Lucia")
    assert inexistente is None