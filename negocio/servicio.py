#estos archivos son lo que coordinan las operaciones del estacionamiento 
# Este archivo contiene las operaciones principales del estacionamiento

from datetime import datetime
from persistencia.base_datos import obtener_sesion
from persistencia.repositorio import Repositorio
from funcional.reportes import resumen_recaudacion
from persistencia.modelos import Vehiculo, Estadia, Suscripcion, Pago
from dominio.modalidades import crear_modalidad, Mensual
from dominio.errores import ValidacionError


class ServicioEstacionamiento:

    # Registrar un nuevo vehiculo
    def registrar_vehiculo(self, patente: str, datos_contacto: str):
        sesion = obtener_sesion()  # Abre una sesion nueva con la base de datos

        try:
            repositorio = Repositorio(sesion)

            # Limpia espacios externos y estandariza la patente en mayusculas
            patente = patente.strip().upper()

            if not patente or not datos_contacto.strip():
                raise ValidacionError("La patente y los datos de contacto son obligatorios.")

            if repositorio.buscar_vehiculo(patente) is not None:
                raise ValidacionError("Ya existe un vehiculo con esa patente.")

            vehiculo = Vehiculo(
                patente=patente,
                datos_contacto=datos_contacto.strip()
            )

            repositorio.guardar_vehiculo(vehiculo)

            sesion.commit()  # Guarda definitivamente el nuevo vehiculo
            return vehiculo

        except Exception:
            sesion.rollback()  # Deshace cambios si ocurre cualquier error
            raise

        finally:
            sesion.close()  # Cierra siempre la sesion al finalizar

    # Registrar el ingreso de un vehiculo
    # Registrar el ingreso de un vehiculo
    def registrar_ingreso(self, patente: str, modalidad: str):
        sesion = obtener_sesion()

        try:
            repositorio = Repositorio(sesion)

            patente = patente.strip().upper()
            vehiculo = repositorio.buscar_vehiculo(patente)

            if vehiculo is None:
                raise ValidacionError("El vehiculo no se encuentra registrado.")

            if repositorio.buscar_estadia_activa(patente) is not None:
                raise ValidacionError("El vehiculo ya tiene una estadia activa.")

            ingreso = datetime.now()
            suscripciones = repositorio.buscar_suscripciones(patente)

            # Revisar si el vehiculo tiene una suscripcion vigente
            suscripcion_vigente = False

            for suscripcion in suscripciones:
                if suscripcion.inicio <= ingreso < suscripcion.termino:
                    suscripcion_vigente = True
                    break

            # Si tiene suscripcion, la estadia queda cubierta
            if suscripcion_vigente:
                tipo_cobro = Mensual()
            else:
                tipo_cobro = crear_modalidad(modalidad)

                if tipo_cobro.nombre == "mensual":
                    raise ValidacionError(
                        "Debe contratar una suscripcion mensual primero."
                    )

            estadia = Estadia(
                id_vehiculo=patente,
                ingreso=ingreso,
                salida=None,
                modalidad_cobro=tipo_cobro.nombre
            )

            repositorio.guardar_estadia(estadia)

            sesion.commit()
            return estadia

        except Exception:
            sesion.rollback()
            raise

        finally:
            sesion.close()

    # Registrar la salida de un vehiculo y su pago
    def registrar_salida(self, patente: str):
        sesion = obtener_sesion()

        try:
            repositorio = Repositorio(sesion)

            patente = patente.strip().upper()
            estadia = repositorio.buscar_estadia_activa(patente)

            if estadia is None:
                raise ValidacionError("El vehiculo no tiene una estadia activa.")

            salida = datetime.now()  # Captura la hora exacta de salida para calcular el tiempo

            modalidad = crear_modalidad(estadia.modalidad_cobro)
            monto = modalidad.calcular_importe(estadia.ingreso, salida)

            estadia.salida = salida

            pago = None

            if monto > 0:
                pago = Pago(
                    monto=monto,
                    modalidad=modalidad.nombre,
                    estadia=estadia
                )

                repositorio.guardar_pago(pago)

            sesion.commit()  # Confirma tanto la hora de salida como el pago generado

            return {
                "estadia": estadia,
                "pago": pago,
                "monto": monto
            }

        except Exception:
            sesion.rollback()
            raise

        finally:
            sesion.close()

    # Contratar una suscripcion mensual y registrar su pago

# Contratar una suscripcion mensual y registrar su pago
    def contratar_suscripcion(self, patente: str):
        sesion = obtener_sesion()

        try:
            repositorio = Repositorio(sesion)

            patente = patente.strip().upper()
            vehiculo = repositorio.buscar_vehiculo(patente)

            if vehiculo is None:
                raise ValidacionError("El vehiculo no se encuentra registrado.")

            inicio = datetime.now()

            modalidad = Mensual()
            termino = modalidad.fecha_termino(inicio)
            monto = modalidad.importe_contratacion()

            suscripciones = repositorio.buscar_suscripciones(patente)

            for suscripcion in suscripciones:
                if inicio < suscripcion.termino and suscripcion.inicio < termino:
                    raise ValidacionError(
                        "El vehiculo ya tiene una suscripcion que se superpone con el nuevo periodo."
                    )

            suscripcion = Suscripcion(
                id_vehiculo=patente,
                inicio=inicio,
                termino=termino
            )

            repositorio.guardar_suscripcion(suscripcion)

            pago = Pago(
                monto=monto,
                modalidad=modalidad.nombre,
                suscripcion=suscripcion
            )

            repositorio.guardar_pago(pago)

            sesion.commit()

            return {
                "suscripcion": suscripcion,
                "pago": pago,
                "monto": monto
            }

        except Exception:
            sesion.rollback()
            raise

        finally:
            sesion.close()


    def listar_vehiculos_activos(self):
        sesion = obtener_sesion()

        try:
            repositorio = Repositorio(sesion)
            return repositorio.listar_vehiculos_activos()

        finally:
            sesion.close()

    def listar_estadias(self):
        sesion = obtener_sesion()

        try:
            repositorio = Repositorio(sesion)
            return repositorio.listar_estadias()

        finally:
            sesion.close()

    def obtener_reporte_recaudacion(self):
        sesion = obtener_sesion()

        try:
            repositorio = Repositorio(sesion)
            pagos = repositorio.listar_pagos()

            return resumen_recaudacion(pagos)

        finally:
            sesion.close()