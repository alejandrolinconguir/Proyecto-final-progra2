:::writing{variant="document" id="62841"}
# Sistema de Administración de Estacionamiento

Proyecto final de Programación 2. Sistema desarrollado en Python para administrar un estacionamiento, permitiendo registrar vehículos, controlar sus ingresos y salidas, gestionar suscripciones y consultar reportes de recaudación.

## Integrantes y distribución de tareas

| Integrante | Usuario GitHub | Tareas |
|---|---|---|
| Jesús Huentemil | @jhuentemil2026-ui | Dominio, modalidades de cobro, errores, funciones puras, reportes funcionales y pruebas |
| Alejandro Linconguir | @alejandrolinconguir | Persistencia con SQLAlchemy y lógica de negocio |
| Alonso Lantaño | @AlonsofDev | Interfaz Tkinter, documentación, informe y UML |

## Tecnologías utilizadas

- Python
- Tkinter para la interfaz gráfica.
- SQLAlchemy para la persistencia de datos.
- SQLite como base de datos.
- Unittest para las pruebas automatizadas.

## Funcionalidades principales

- Registro de vehículos mediante su patente y datos de contacto.
- Registro de ingresos y salidas del estacionamiento.
- Cobro por minuto y tarifa diaria.
- Contratación y gestión de suscripciones mensuales.
- Historial de estadías.
- Reportes de recaudación total y por modalidad de cobro.
- Almacenamiento de información mediante SQLite.

## Tarifas

| Modalidad | Tarifa |
|---|---:|
| Por minuto | $30 por minuto |
| Diaria | $12.000 por cada 24 horas |
| Mensual | $90.000 por 30 días consecutivos |

## Instalación y ejecución

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/alejandrolinconguir/Proyecto-final-progra2.git
   ```

2. Entrar a la carpeta:

   ```bash
   cd Proyecto-final-progra2
   ```

3. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Ejecutar el sistema:

   ```bash
   python main.py
   ```

## Ejecución de pruebas

Para ejecutar las pruebas automatizadas del proyecto:

```bash
py -m unittest discover -s tests -t . -v
```

Las pruebas permiten verificar el funcionamiento de las reglas del dominio y los cálculos implementados.

## Persistencia de datos

El sistema utiliza SQLite mediante SQLAlchemy. La información se almacena localmente en el archivo `Sistema_estacionamiento.db`.

:::