
import tkinter as tk
from tkinter import ttk, messagebox

from negocio.servicio import ServicioEstacionamiento


class InterfazEstacionamiento:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Sistema de Estacionamiento")
        self.ventana.geometry("1050x650")
        self.ventana.minsize(900, 600)

        self.servicio = ServicioEstacionamiento()

        self.configurar_estilos()
        self.crear_estructura()
        self.mostrar_inicio()

    def configurar_estilos(self):
        self.estilo = ttk.Style()
        self.estilo.theme_use("clam")

        self.estilo.configure(
            "TFrame",
            background="#F1F5F9"
        )

        self.estilo.configure(
            "TLabel",
            background="#F1F5F9",
            foreground="#1E293B",
            font=("Arial", 11)
        )

        self.estilo.configure(
            "Titulo.TLabel",
            font=("Arial", 23, "bold"),
            foreground="#0F172A"
        )

        self.estilo.configure(
            "TButton",
            font=("Arial", 10, "bold"),
            padding=10
        )

        self.estilo.configure(
            "Treeview",
            font=("Arial", 10),
            rowheight=30
        )

        self.estilo.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )

    def crear_estructura(self):
        self.menu = tk.Frame(
            self.ventana,
            bg="#172554",
            width=220
        )
        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)

        tk.Label(
            self.menu,
            text="PARKING SYSTEM",
            bg="#172554",
            fg="white",
            font=("Arial", 17, "bold")
        ).pack(pady=(30, 5))

        tk.Label(
            self.menu,
            text="Administración",
            bg="#172554",
            fg="#CBD5E1",
            font=("Arial", 10)
        ).pack(pady=(0, 30))

        opciones = [
            ("Inicio", self.mostrar_inicio),
            ("Registrar vehículo", self.mostrar_vehiculos),
            ("Registrar ingreso", self.mostrar_ingreso),
            ("Registrar salida", self.mostrar_salida),
            ("Suscripciones", self.mostrar_suscripcion),
            ("Historial", self.mostrar_historial),
            ("Reportes", self.mostrar_reportes),
        ]

        for nombre, comando in opciones:
            tk.Button(
                self.menu,
                text=nombre,
                command=comando,
                bg="#1E3A5F",
                fg="white",
                activebackground="#2563EB",
                activeforeground="white",
                font=("Arial", 10, "bold"),
                relief="flat",
                anchor="w",
                padx=20,
                pady=13,
                cursor="hand2"
            ).pack(fill="x", padx=12, pady=4)

        self.contenido = ttk.Frame(self.ventana, padding=25)
        self.contenido.pack(
            side="right",
            fill="both",
            expand=True
        )

    def limpiar_contenido(self):
        for widget in self.contenido.winfo_children():
            widget.destroy()

    def crear_titulo(self, titulo, descripcion):
        ttk.Label(
            self.contenido,
            text=titulo,
            style="Titulo.TLabel"
        ).pack(anchor="w", pady=(0, 5))

        ttk.Label(
            self.contenido,
            text=descripcion
        ).pack(anchor="w", pady=(0, 25))

    def crear_formulario(self, titulo, descripcion, campos, boton, accion):
        self.limpiar_contenido()
        self.crear_titulo(titulo, descripcion)

        formulario = ttk.LabelFrame(
            self.contenido,
            text="Datos del formulario",
            padding=25
        )
        formulario.pack(fill="x", pady=10)

        entradas = {}

        for nombre, tipo in campos:
            ttk.Label(
                formulario,
                text=nombre
            ).pack(anchor="w", pady=(10, 5))

            if tipo == "modalidad":
                entrada = ttk.Combobox(
                    formulario,
                    values=["Por minuto", "Diaria"],
                    state="readonly",
                    width=40
                )
                entrada.current(0)
            else:
                entrada = ttk.Entry(formulario, width=43)

            entrada.pack(anchor="w", pady=5)
            entradas[nombre] = entrada

        ttk.Button(
            formulario,
            text=boton,
            command=lambda: accion(entradas)
        ).pack(anchor="w", pady=25)


    def mostrar_inicio(self):
        self.limpiar_contenido()
        self.crear_titulo(
            "Panel principal",
            "Bienvenido al sistema de administración del estacionamiento."
        )

        tarjetas = ttk.Frame(self.contenido)
        tarjetas.pack(fill="x", pady=15)

        for titulo, descripcion in [
            ("Vehículos", "Administración de registros"),
            ("Ingresos", "Control de entradas"),
            ("Salidas", "Control de cobros"),
        ]:
            tarjeta = ttk.LabelFrame(
                tarjetas,
                text=titulo,
                padding=20
            )
            tarjeta.pack(
                side="left",
                fill="both",
                expand=True,
                padx=7
            )

            ttk.Label(
                tarjeta,
                text=descripcion,
                wraplength=170
            ).pack()

        # Vehículos que se encuentran estacionados
        ttk.Label(
            self.contenido,
            text="Vehículos actualmente estacionados",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", pady=(20, 10))

        columnas = ("patente", "ingreso", "modalidad")

        tabla = ttk.Treeview(
            self.contenido,
            columns=columnas,
            show="headings",
            height=7
        )

        tabla.heading("patente", text="Patente")
        tabla.heading("ingreso", text="Fecha de ingreso")
        tabla.heading("modalidad", text="Modalidad de cobro")

        tabla.column("patente", width=130, anchor="center")
        tabla.column("ingreso", width=200, anchor="center")
        tabla.column("modalidad", width=180, anchor="center")

        tabla.pack(fill="x", pady=5)

        try:
            estadias = self.servicio.listar_vehiculos_activos()

            for estadia in estadias:
                ingreso = estadia.ingreso

                if ingreso:
                    ingreso = ingreso.strftime("%d-%m-%Y %H:%M")
                else:
                    ingreso = "No disponible"

                tabla.insert(
                    "",
                    "end",
                    values=(
                        estadia.id_vehiculo,
                        ingreso,
                        estadia.modalidad_cobro
                    )
                )

            if not estadias:
                ttk.Label(
                    self.contenido,
                    text="No hay vehículos estacionados actualmente."
                ).pack(anchor="w", pady=5)

        except Exception as error:
            ttk.Label(
                self.contenido,
                text=f"No se pudieron cargar los vehículos: {error}"
            ).pack(anchor="w", pady=5)

        ttk.Label(
            self.contenido,
            text="Acciones disponibles",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", pady=(20, 15))

        ttk.Button(
            self.contenido,
            text="Registrar vehículo",
            command=self.mostrar_vehiculos
        ).pack(anchor="w", pady=5)

        ttk.Button(
            self.contenido,
            text="Registrar ingreso",
            command=self.mostrar_ingreso
        ).pack(anchor="w", pady=5)

        ttk.Button(
            self.contenido,
            text="Registrar salida",
            command=self.mostrar_salida
        ).pack(anchor="w", pady=5)

    def mostrar_vehiculos(self):
        self.crear_formulario(
            "Registro de vehículos",
            "Ingrese los datos del nuevo vehículo.",
            [
                ("Patente:", "texto"),
                ("Datos de contacto:", "texto")
            ],
            "Registrar vehículo",
            self.registrar_vehiculo
        )

    def registrar_vehiculo(self, entradas):
        try:
            vehiculo = self.servicio.registrar_vehiculo(
                entradas["Patente:"].get(),
                entradas["Datos de contacto:"].get()
            )

            messagebox.showinfo(
                "Registro exitoso",
                f"Vehículo {vehiculo.patente} registrado correctamente."
            )

            self.mostrar_vehiculos()

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def mostrar_historial(self):
        self.limpiar_contenido()
        self.crear_titulo(
            "Historial de estadías",
            "Consulta los ingresos, salidas y pagos registrados."
        )

        columnas = ("patente", "ingreso", "salida", "modalidad", "monto")

        tabla = ttk.Treeview(
            self.contenido,
            columns=columnas,
            show="headings",
            height=12
        )

        tabla.heading("patente", text="Patente")
        tabla.heading("ingreso", text="Fecha de ingreso")
        tabla.heading("salida", text="Fecha de salida")
        tabla.heading("modalidad", text="Modalidad")
        tabla.heading("monto", text="Monto pagado")

        tabla.column("patente", width=100, anchor="center")
        tabla.column("ingreso", width=155, anchor="center")
        tabla.column("salida", width=155, anchor="center")
        tabla.column("modalidad", width=110, anchor="center")
        tabla.column("monto", width=130, anchor="center")

        tabla.pack(fill="both", expand=True, pady=10)

        try:
            estadias = self.servicio.listar_estadias()

            for estadia in estadias:
                ingreso = (
                    estadia.ingreso.strftime("%d-%m-%Y %H:%M")
                    if estadia.ingreso else "No disponible"
                )

                salida = (
                    estadia.salida.strftime("%d-%m-%Y %H:%M")
                    if estadia.salida else "En curso"
                )

                monto = sum(
                    float(pago.monto) for pago in estadia.pagos
                )

                monto_texto = (
                    f"${monto:,.0f}".replace(",", ".")
                    if monto > 0 else "Sin cobro adicional"
                )

                tabla.insert(
                    "",
                    "end",
                    values=(
                        estadia.id_vehiculo,
                        ingreso,
                        salida,
                        estadia.modalidad_cobro,
                        monto_texto
                    )
                )

            if not estadias:
                ttk.Label(
                    self.contenido,
                    text="Todavía no existen estadías registradas."
                ).pack(anchor="w", pady=5)

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"No se pudo cargar el historial: {error}"
            ) 

    def mostrar_ingreso(self):
        self.crear_formulario(
            "Registrar ingreso",
            "Registre la entrada de un vehículo.",
            [
                ("Patente:", "texto"),
                ("Modalidad de cobro:", "modalidad")
            ],
            "Registrar ingreso",
            self.registrar_ingreso
        )

    def registrar_ingreso(self, entradas):
        try:
            modalidades = {
                "Por minuto": "minuto",
                "Diaria": "diaria"
            }

            estadia = self.servicio.registrar_ingreso(
                entradas["Patente:"].get(),
                modalidades[entradas["Modalidad de cobro:"].get()]
            )

            messagebox.showinfo(
                "Ingreso registrado",
                f"Vehículo: {estadia.id_vehiculo}\n"
                f"Fecha: {estadia.ingreso}"
            )

            self.mostrar_inicio()

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def mostrar_salida(self):
        self.crear_formulario(
            "Registrar salida",
            "Ingrese la patente para calcular el cobro.",
            [
                ("Patente:", "texto")
            ],
            "Registrar salida y calcular cobro",
            self.registrar_salida
        )

    def registrar_salida(self, entradas):
        try:
            resultado = self.servicio.registrar_salida(
                entradas["Patente:"].get()
            )

            monto = resultado["monto"]

            messagebox.showinfo(
                "Salida registrada",
                f"Vehículo: {resultado['estadia'].id_vehiculo}\n"
                f"Total a pagar: ${monto:,}".replace(",", ".")
            )

            self.mostrar_inicio()

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def mostrar_suscripcion(self):
        self.crear_formulario(
            "Suscripción mensual",
            "Contrate una suscripción para un vehículo registrado.",
            [
                ("Patente:", "texto")
            ],
            "Contratar suscripción ($90.000)",
            self.contratar_suscripcion
        )

    def contratar_suscripcion(self, entradas):
        try:
            resultado = self.servicio.contratar_suscripcion(
                entradas["Patente:"].get()
            )

            messagebox.showinfo(
                "Suscripción contratada",
                f"Vehículo: {resultado['suscripcion'].id_vehiculo}\n"
                f"Total pagado: ${resultado['monto']:,}".replace(",", ".")
                + "\nDuración: 30 días"
            )

            self.mostrar_inicio()

        except Exception as error:
            messagebox.showerror("Error", str(error))


    def mostrar_reportes(self):
        self.limpiar_contenido()

        self.crear_titulo(
            "Reportes de recaudación",
            "Resumen de todos los pagos registrados en el estacionamiento."
        )

        try:
            reporte = self.servicio.obtener_reporte_recaudacion()

            total = reporte["total"]
            modalidades = reporte["por_modalidad"]
            cantidad = reporte["cantidad_pagos"]

            ttk.Label(
                self.contenido,
                text=f"RECAUDACIÓN TOTAL: ${total:,}".replace(",", "."),
                font=("Arial", 22, "bold"),
                foreground="#15803D"
            ).pack(anchor="w", pady=15)

            ttk.Label(
                self.contenido,
                text=f"Cantidad de pagos registrados: {cantidad}",
                font=("Arial", 12)
            ).pack(anchor="w", pady=10)

            tabla = ttk.Treeview(
                self.contenido,
                columns=("modalidad", "monto"),
                show="headings",
                height=4
            )

            tabla.heading("modalidad", text="Modalidad")
            tabla.heading("monto", text="Total recaudado")

            tabla.column("modalidad", width=200, anchor="center")
            tabla.column("monto", width=200, anchor="center")

            tabla.pack(fill="x", pady=15)

            nombres = {
                "minuto": "Por minuto",
                "diaria": "Tarifa diaria",
                "mensual": "Suscripciones"
            }

            for modalidad, monto in modalidades.items():
                tabla.insert(
                    "",
                    "end",
                    values=(
                        nombres.get(modalidad, modalidad),
                        f"${monto:,}".replace(",", ".")
                    )
                )

            ttk.Button(
                self.contenido,
                text="Actualizar reporte",
                command=self.mostrar_reportes
            ).pack(anchor="w", pady=15)

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"No se pudo generar el reporte: {error}"
            )






def iniciar_interfaz():
    ventana = tk.Tk()
    InterfazEstacionamiento(ventana)
    ventana.mainloop()

    