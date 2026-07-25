# Sistema de Registro de Estudiantes - Sistemas Ágiles

## 1. Descripción del sistema
Sistema desarrollado en Python orientado al registro de estudiantes, control de calificaciones (escala máxima de 10 puntos por nota), sumatorias y determinación automática de estados académicos (Aprobado / Reprobado).

## 2. Objetivo de la actividad
Aplicar principios de Código Limpio, técnicas de Refactorización, diseño orientado al cambio, pruebas automatizadas mediante Pytest y control de versiones con Git y GitHub.

## 3. Funcionamiento general
- **Registro:** Ingresa el nombre del estudiante y tres notas válidas (0 a 10).
- **Listado:** Muestra todos los estudiantes registrados junto con sus notas, sumatorias y estados.
- **Búsqueda:** Permite consultar los detalles de un estudiante específico por su nombre.

## 4. Mejoras realizadas (Refactorización)
- Implementación de Programación Orientada a Objetos mediante clases (`Estudiante` y `SistemaRegistro`) para separar responsabilidades.
- Eliminación de código duplicado en las validaciones de notas.
- Incorporación de manejo de excepciones robusto (`ValueError`) ante datos incorrectos.
- Incremento significativo de la legibilidad, escalabilidad y mantenibilidad del software.

## 5. Pruebas implementadas
Se desarrollaron pruebas unitarias utilizando **Pytest** para comprobar:
- Creación correcta de objetos y cálculo de sumas.
- Validación estricta de nombres vacíos o incorrectos.
- Validación de rangos de notas erróneos (< 0 o > 10).
- Determinación correcta de estados académicos.
- Flujo de registro y búsqueda de estudiantes.

## 6. Instrucciones para ejecutar el proyecto y las pruebas

### Ejecutar el programa principal:
```bash
python estudiantes.py