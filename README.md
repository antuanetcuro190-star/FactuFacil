# FactuFacil 🚀

FactuFacil es una aplicación web ligera diseñada para pequeños negocios en Perú que necesitan emitir comprobantes de pago de manera rápida y sencilla. Cumple con las necesidades básicas de registro de ventas y control de historial.

## Características

*   **Registro y Autenticación:** Los negocios pueden registrarse con su nombre comercial.
*   **Emisión de Comprobantes:** Generación de boletas con numeración correlativa automática.
*   **Cálculo Automático:** Suma total basada en cantidades y precios unitarios.
*   **Dashboard:** Resumen mensual de actividad.
*   **Límite Mensual:** Incluye una lógica de negocio que sugiere un límite de **30 comprobantes mensuales** para el plan gratuito.
*   **Historial:** Consulta de todos los comprobantes emitidos.

## Requisitos Previos

*   Python 3.8 o superior.
*   Pip (gestor de paquetes de Python).

## Instalación

1.  **Clonar el repositorio** (o descargar los archivos):
    ```bash
    git clone <url-del-repositorio>
    cd FactuFacil
    ```

2.  **Crear un entorno virtual:**
    Se recomienda usar un entorno virtual para mantener las dependencias aisladas.
    ```bash
    # En Windows
    python -m venv venv
    .\venv\Scripts\activate

    # En macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instalar las dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

## Ejecución

Para iniciar la aplicación en modo desarrollo:

```bash
python app.py
```

La aplicación estará disponible en `http://127.0.0.1:5000`.

## Credenciales de demostración

No hay cuentas preconfiguradas incluidas en el repositorio. Debes registrarte como nuevo usuario desde la interfaz de registro.

## Variables de entorno opcionales

* `SECRET_KEY`: Clave secreta de Flask. Si no se define, se usa un valor por defecto para desarrollo.
* `DATABASE_URL`: URI de la base de datos SQLite. Si no se define, se usa `sqlite:///factufacil.db`.
* `MONTHLY_RECEIPT_LIMIT`: Límite mensual de comprobantes. Por defecto es `30`.

## Ejecución de Pruebas

El proyecto utiliza **Pytest** para asegurar la calidad del código. Para ejecutar las pruebas unitarias e integrales:

```bash
pytest
```

## Estructura del Proyecto

*   `app.py`: Factoría de la aplicación y configuración principal.
*   `models.py`: Definición de modelos de base de datos (Usuario, Comprobante, Items).
*   `auth/`: Módulo de gestión de usuarios.
*   `comprobantes/`: Módulo de lógica de facturación.
*   `dashboard/`: Panel principal del usuario.
*   `static/`: Archivos estáticos (CSS personalizado).
*   `templates/`: Plantillas HTML con Jinja2.
*   `tests/`: Suite de pruebas automatizadas.

## Consideraciones de Negocio

*   **Límite de 30 Comprobantes:** El sistema monitorea la cantidad de comprobantes emitidos en el mes actual. Si el usuario llega a 30, se mostrará una advertencia en el dashboard recomendando una actualización de plan, permitiendo mantener el control del volumen de ventas.

---
Desarrollado siguiendo las mejores prácticas de PEP8 y desarrollo ágil.
