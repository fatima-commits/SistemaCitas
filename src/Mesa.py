"""Clase Mesa (Tarjeta CRC 2)."""
from Enums import EstadoMesa
from Errores import ReglaNegocioError

# SUP-01: límites de las mesas definidos como constantes.
NUMERO_MESA_MINIMO = 1
NUMERO_MESA_MAXIMO = 40
CAPACIDAD_MESA_MINIMA = 1
CAPACIDAD_MESA_MAXIMA = 12


class Mesa:
    def __init__(self, numero, capacidad):
        # REFACTOR con el codigo de antes: números mágicos 40 y 12 (SUP-01).
        # con la REFACTORIZACION R-05: Estos números se movieron a constantes definidas.
        if not NUMERO_MESA_MINIMO <= numero <= NUMERO_MESA_MAXIMO:
            raise ReglaNegocioError(
                f"El número de mesa debe estar entre "
                f"{NUMERO_MESA_MINIMO} y {NUMERO_MESA_MAXIMO}."
        )
        if not CAPACIDAD_MESA_MINIMA <= capacidad <= CAPACIDAD_MESA_MAXIMA:
            raise ReglaNegocioError(
                f"La capacidad debe estar entre "
                f"{CAPACIDAD_MESA_MINIMA} y {CAPACIDAD_MESA_MAXIMA}."
        )
        self._numero = numero
        self._capacidad = capacidad
        self._estado = EstadoMesa.LIBRE

    @property
    def numero(self):
        return self._numero

    @property
    def capacidad(self):
        return self._capacidad

    @property
    def estado(self):
        return self._estado

    def esta_libre(self):
        return self._estado == EstadoMesa.LIBRE

    def ocupar(self):
        """RN-03, RN-04: una mesa ocupada no puede abrir otra cuenta."""
        if not self.esta_libre():
            raise ReglaNegocioError(f"La mesa {self._numero} ya está ocupada (RN-03).")
        self._estado = EstadoMesa.OCUPADA

    def liberar(self):
        """RN-04."""
        self._estado = EstadoMesa.LIBRE
