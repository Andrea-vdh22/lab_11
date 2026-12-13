class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            return True
        return False

    def retirar(self, monto):
        if 0 < monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

    def consultar_saldo(self):
        return self.saldo


cuenta = CuentaBancaria("Andrea", 500)
print("Saldo inicial:", cuenta.consultar_saldo())

# Pruebas fijas: depositar(100), retirar(200) y retirar(600)
exito_dep = cuenta.depositar(100)
print("¿Depósito de 100 exitoso?:", exito_dep, "| Saldo:", cuenta.consultar_saldo())

exito_ret1 = cuenta.retirar(200)
print("¿Retiro de 200 exitoso?:", exito_ret1, "| Saldo:", cuenta.consultar_saldo())

exito_ret2 = cuenta.retirar(600)
if not exito_ret2:
    print("Error: no se pudo retirar 600 porque supera el saldo disponible.")
print("¿Retiro de 600 exitoso?:", exito_ret2, "| Saldo final:", cuenta.consultar_saldo())
