# Preguntas del laboratorio
"""
## Predicciones antes de ejecutar

- **Ejercicio 1:** `depositar(cuenta_1, 50)` devolverá `True` y su saldo pasará a `150`. `depositar(cuenta_2, -30)` devolverá `False` porque el monto no es positivo, manteniendo su saldo en `200`.
- **Ejercicio 3:** Con saldo inicial de `500`, `depositar(100)` devolverá `True` (saldo `600`); `retirar(200)` devolverá `True` (saldo `400`); `retirar(600)` devolverá `False` porque supera los `400` disponibles, dejando el saldo final en `400`.
- **Ejercicio 4 (Validación de edad negativa):** Si se intenta crear una persona con edad menor a `0`, el constructor la corrige automáticamente asignando `0` para evitar estados irreales.

## ¿Cuál es la diferencia entre una clase y un objeto?

Una **clase** es el molde, plantilla o plano general que define qué atributos (datos) y métodos (acciones) tendrá un tipo de entidad (por ejemplo, `CuentaBancaria` o `Persona`). Un **objeto** (o instancia) es un ejemplar concreto creado a partir de esa clase con sus propios valores específicos e independientes en memoria (por ejemplo, `cuenta_1` de Andrea y `cuenta_2` de Luis).

## ¿Qué significa `self`?

`self` es una referencia al propio objeto (instancia) que está ejecutando el método en ese instante. Sirve para que Python distinga a cuál objeto específico pertenecen los atributos que se están leyendo o modificando (por ejemplo, `self.saldo` modifica el saldo de esa cuenta en particular y no el de las demás).

## Un error que detecté y cómo lo corregí

Al implementar la validación de retiros en el Ejercicio 3, inicialmente solo comprobé `monto <= self.saldo`, lo que permitiría retirar montos negativos (que sumarían dinero en lugar de restarlo). Lo corregí exigiendo `0 < monto <= self.saldo` para asegurar que el monto sea estrictamente positivo y no supere el disponible.

## Dudas para el jueves

- ¿Cuándo conviene más usar atributos públicos directamente frente a crear métodos específicos como `consultar_saldo()` para leerlos?
"""