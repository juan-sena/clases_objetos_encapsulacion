class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self._titular = titular
        self._saldo = saldo

    # Propiedad solo lectura
    @property
    def titular(self):
        return self._titular

    # Propiedad saldo
    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, nuevo_saldo):
        if nuevo_saldo < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = nuevo_saldo

    # Método para depositar dinero
    def depositar(self, cantidad):
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False

    # Método para retirar dinero
    def retirar(self, cantidad):
        if cantidad > 0 and cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False


# Prueba de la clase
def main():
    cuenta = CuentaBancaria("Juan Pérez", 1000)

    print("Titular:", cuenta.titular)
    print("Saldo inicial:", cuenta.saldo)

    # Depositar dinero
    print("\nDepósito de 500:")
    print(cuenta.depositar(500))
    print("Saldo actual:", cuenta.saldo)

    # Retirar dinero
    print("\nRetiro de 300:")
    print(cuenta.retirar(300))
    print("Saldo actual:", cuenta.saldo)

    # Intentar retirar más dinero del disponible
    print("\nRetiro de 2000:")
    print(cuenta.retirar(2000))
    print("Saldo actual:", cuenta.saldo)

    # Intentar saldo negativo
    print("\nIntentando asignar saldo negativo:")
    try:
        cuenta.saldo = -100
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()