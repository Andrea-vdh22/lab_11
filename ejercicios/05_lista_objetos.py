class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def es_mayor_de_edad(self):
        return self.edad >= 18


def obtener_mayor_edad(lista_personas):
    if len(lista_personas) == 0:
        return None
    mayor = lista_personas[0]
    for p in lista_personas:
        if p.edad > mayor.edad:
            mayor = p
    return mayor


personas = [
    Persona("Andrea", 19, "Informática"),
    Persona("Luis", 17, "Derecho"),
    Persona("Valeria", 22, "Informática"),
    Persona("Diego", 20, "Economía")
]

# 1. Imprimir nombres y contar mayores de edad
mayores = 0
suma_edades = 0

print("Lista de estudiantes:")
for persona in personas:
    print("-", persona.nombre)
    suma_edades += persona.edad
    if persona.es_mayor_de_edad():
        mayores += 1

print("\nCantidad de mayores de edad:", mayores)

# 2. Lista filtrada por carrera
carrera_buscar = "Informática"
filtrados = []
for persona in personas:
    if persona.carrera == carrera_buscar:
        filtrados.append(persona.nombre)

print(f"Estudiantes de {carrera_buscar}:", filtrados)

# 3. Promedio de edad evitando división entre cero
if len(personas) > 0:
    promedio = suma_edades / len(personas)
else:
    promedio = 0

print("Promedio de edad:", promedio)

# 4. Extensión opcional: persona de mayor edad
persona_mayor = obtener_mayor_edad(personas)
if persona_mayor is not None:
    print(f"Persona de mayor edad: {persona_mayor.nombre} ({persona_mayor.edad} años)")