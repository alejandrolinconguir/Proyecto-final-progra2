from persistencia.base_datos import crear_tablas
from interfaz import iniciar_interfaz


if __name__ == "__main__":
    crear_tablas()
    iniciar_interfaz()