# Sistema de Turnos - ULS

Aplicación web de gestión de filas en tiempo real, diseñada específicamente para ser desplegada en pantallas de TV (Modo Kiosco) y dispositivos móviles para operadores. Utiliza **Flask** y **WebSockets** para garantizar una experiencia fluida y sin recargas.

## 🚀 Características Principales

### 📺 Pantalla Pública (Modo TV)
* **Diseño "Kiosco":** Interfaz optimizada para pantallas grandes (`100vh`), sin barras de desplazamiento y con fuentes dinámicas que se adaptan al tamaño del monitor.
* **Actualización en Tiempo Real:** Uso de `Socket.IO` para recibir llamados, actualizaciones de historial y resumen de estados instantáneamente sin recargar la página (`F5` no es necesario).
* **Sidebar Informativa:** Muestra un resumen estático del último número llamado por cada servicio, garantizando visibilidad incluso cuando un solo servicio monopoliza el historial.
* **Lógica de Resiliencia:** * Reconexión automática ante caídas de internet sin bloquear el audio.
    * Indicador visual discreto (punto rojo) en caso de desconexión.
    * "Ping Keep-Alive" para evitar que los navegadores de Smart TVs "duerman" la conexión.
* **Manejo VIP:** Alertas visuales para atención preferencial que ajustan dinámicamente el tamaño de los números para mantener la simetría del diseño.

### 📱 Panel de Operador y Admin
* **Dashboard de Administración:** Gestión completa de Servicios (colores, visibilidad), Usuarios y Tickets.
* **Vista Móvil:** Interfaz simplificada para que los funcionarios llamen tickets desde sus celulares o tablets.
* **Métricas:** Visualización de tickets en espera, atendidos y perdidos.

## 🛠️ Tecnologías Utilizadas

* **Backend:** Python 3, Flask.
* **Real-time:** Flask-SocketIO (Eventlet).
* **Base de Datos:** SQLAlchemy (SQLite para dev, PostgreSQL para producción).
* **Frontend:** HTML5, CSS3 (Flexbox/Grid), JavaScript (Vanilla).
* **Despliegue:** Configurado para Render (Gunicorn + Eventlet).

## ⚙️ Instalación y Configuración Local

1.  **Clonar el repositorio:**
    ```bash
    git clone <url-del-repositorio>
    cd sistema-de-turnos
    ```

2.  **Crear entorno virtual:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    ```

3.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configurar Base de Datos:**
    El sistema viene con scripts de utilidad para inicializar la BD.
    ```bash
    # Crea las tablas iniciales
    python create_db.py
    
    # (Opcional) Crea un usuario administrador por defecto
    python create_user.py
    ```

5.  **Ejecutar la aplicación:**
    ```bash
    python run.py
    ```
    Acceder en: `http://localhost:5000`

## ☁️ Despliegue en Render

El proyecto incluye un archivo `build.sh` para facilitar el despliegue en la nube.

1.  **Build Command:** `./build.sh`
2.  **Start Command:** `gunicorn --worker-class eventlet -w 1 run:app`
3.  **Variables de Entorno necesarias:**
    * `SECRET_KEY`: Una cadena segura al azar.
    * `DATABASE_URL`: URL de conexión a PostgreSQL (Internal URL en Render).

## 📖 Guía de Uso Rápido

### Pantalla Pública
Conecta una TV vía HDMI y abre la ruta raíz `/`.
* Haz clic una vez en la pantalla para activar el audio (política de navegadores).
* El sistema se mantendrá activo y reconectará solo si hay fallos de red.

### Gestión de Servicios
* **Colores:** Asigna colores Hexadecimales a cada servicio para fácil identificación en la TV.
* **Visibilidad:** Puedes ocultar servicios temporalmente (ej. "Matrículas" fuera de temporada) desde el panel de admin sin borrarlos.

### Atención Preferencial (VIP)
Al crear un ticket o llamar, si se marca como "Preferencial", la pantalla pública mostrará una alerta roja y ajustará los tamaños automáticamente para destacar el llamado.

---
Desarrollado para la Universidad de La Serena.