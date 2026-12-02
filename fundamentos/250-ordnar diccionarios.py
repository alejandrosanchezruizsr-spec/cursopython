# Lista de alumnos
alumnos = [
    {"nombre": "Carlos", "edad": 20},
    {"nombre": "Ana", "edad": 18},
    {"nombre": "Pedro", "edad": 20},
    {"nombre": "Luis", "edad": 19},
    {"nombre": "Maria", "edad": 18}
]

# Ordenar por edad y luego por nombre
alumnos_ordenados = sorted(
    alumnos,
    key=lambda alumno: (alumno["edad"], alumno["nombre"])
)

# Mostrar los resultados
print("Lista de alumnos ordenada:")

for alumno in alumnos_ordenados:
    print("Nombre:", alumno["nombre"])
    print("Edad:", alumno["edad"])
    print("-------------------")