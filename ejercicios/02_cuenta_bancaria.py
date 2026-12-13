class CuentaBancaria:
    def __init__(self, titular, saldo):
        # self hace referencia a la instancia (objeto) específica que se está
        # creando o utilizando en ese momento, permitiendo guardar sus propios datos.
        # Diferencia: la clase es el molde general (CuentaBancaria), mientras que
        # la instancia es cada objeto individual creado a partir de ella (cuenta_1, cuenta_2).
        self.titular = titular
        self.saldo = saldo


cuenta_1 = CuentaBancaria("Andrea", 500)
cuenta_2 = CuentaBancaria("Luis", 1000)

print(f"Cuenta 1 -> Titular: {cuenta_1.titular}, Saldo: {cuenta_1.saldo}")
print(f"Cuenta 2 -> Titular: {cuenta_2.titular}, Saldo: {cuenta_2.saldo}")

# Modificamos directamente el saldo de uno para comprobar independencia
cuenta_1.saldo = 750

print("\nDespués de modificar cuenta_1:")
print(f"Cuenta 1 -> Saldo: {cuenta_1.saldo}")
print(f"Cuenta 2 -> Saldo: {cuenta_2.saldo}")
