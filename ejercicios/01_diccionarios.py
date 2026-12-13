def depositar(cuenta, monto):
    if monto > 0:
        cuenta["saldo"] += monto
        return True
    return False


cuenta_1 = {"titular": "Andrea", "saldo": 100}
cuenta_2 = {"titular": "Carlos", "saldo": 200}

# Depósito válido a la primera cuenta y uno inválido a la segunda
print("Depósito cuenta 1:", depositar(cuenta_1, 50))
print("Depósito cuenta 2:", depositar(cuenta_2, -30))

print("Saldo cuenta 1:", cuenta_1["saldo"])
print("Saldo cuenta 2:", cuenta_2["saldo"])