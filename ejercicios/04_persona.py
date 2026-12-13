class Persona:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        # Validación: si la edad es negativa, se asigna 0 por defecto
        if edad < 0:
            self.edad = 0
        else:
            self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        return f"Hola, soy {self.nombre}, tengo {self.edad} años y estudio {self.carrera}."

    def cumplir_anios(self):
        self.edad += 1

    def es_mayor_de_edad(self):
        return self.edad >= 18


persona_1 = Persona("Andrea", 17, "Ingeniería en Informática")
persona_2 = Persona("Mateo", 20, "Arquitectura")

print(persona_1.presentarse())
print(persona_2.presentarse())

# Transición de 17 a 18 años
print(f"\n¿{persona_1.nombre} es mayor de edad con {persona_1.edad}?:", persona_1.es_mayor_de_edad())
persona_1.cumplir_anios()
print(f"Después de cumplir años ({persona_1.edad}):", persona_1.es_mayor_de_edad())

# Prueba con edad negativa
persona_invalida = Persona("Sofía", -5, "Medicina")
print("\nEdad asignada tras ingresar -5:", persona_invalida.edad)

