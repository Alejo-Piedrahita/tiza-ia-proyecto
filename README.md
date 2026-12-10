# ⚖️ Tiza IA - Plataforma Web de Consultas Jurídicas Asistidas por IA

Tiza IA es una plataforma SaaS diseñada para brindar asesoría legal educativa a rectores y directivos docentes. El sistema integra Inteligencia Artificial (Google Gemini) para resolver consultas legales, gestiona usuarios con altos estándares de seguridad (Auth0, JWT) y protege la información confidencial mediante cifrado AES-256.

## 📋 Tabla de Contenidos
1. [Decisiones Arquitectónicas](#-decisiones-arquitectónicas)
2. [Stack Tecnológico](#-stack-tecnológico)
3. [Características Principales](#-características-principales)
4. [Instalación y Configuración Local](#-instalación-y-configuración-local)
5. [Capturas de Pantalla](#-capturas-de-pantalla)
6. [Desarrollo Asistido por IA](#-desarrollo-asistido-por-ia)

---

## 🏗️ Decisiones Arquitectónicas

Para este proyecto se optó por una **Arquitectura Cliente-Servidor** con APIs RESTful, descartando el monolito tradicional. 
*   **¿Por qué Python y no Java?** Se eligió Python con Django por su ecosistema nativo para Inteligencia Artificial, su rapidez de desarrollo ("baterías incluidas") para implementar seguridad y su facilidad para la criptografía. Java (Spring Boot) habría requerido mucha más configuración inicial para un MVP de un semestre.
*   **Base de datos relacional:** PostgreSQL se eligió por su robustez y compatibilidad con el ORM de Django.

---

## 🛠️ Stack Tecnológico y Versiones

El proyecto fue construido utilizando las siguientes versiones exactas:

**Backend:**
*   Python: `3.13`
*   Django: `6.1.3`
*   Django REST Framework: `3.18.3`
*   PostgreSQL: `18.3` (Driver: `psycopg2-binary==2.9.13`)

**Seguridad y Autenticación:**
*   SimpleJWT: `5.5.1` y PyJWT: `2.15.1`
*   Auth0 (OAuth 2.0)
*   Cryptography (AES-256): `50.0.2`

**Frontend:**
*   HTML5, CSS3, JavaScript (Vanilla)
*   Fuentes: Poppins y DM Sans (Google Fonts)

**Otras librerías:**
*   django-environ: `0.14.0` (Manejo de variables de entorno)
*   requests: `2.34.2` (Conexión con la API de Gemini)

---

## ✨ Características Principales

1.  **Módulo de Identidad (IAM):** Registro y Login seguro con JWT (Access y Refresh tokens). Integración con Auth0.
2.  **Control de Acceso (RBAC):** Roles definidos (Administrador vs. Rector). El sistema bloquea rutas no autorizadas (Error 403).
3.  **Núcleo de IA con Memoria:** Integración con Google AI Studio (Gemini 3.5 Flash Lite). El sistema guarda el historial en "Hilos" (Chats) para que la IA mantenga el contexto del caso legal.
4.  **Cifrado Extremo a Extremo (En Reposo):** Todos los mensajes se guardan en PostgreSQL cifrados con AES-256. Solo se descifran en la memoria RAM cuando el dueño consulta su historial.
5.  **Simulación de Pasarela de Pagos (SaaS):** Plan Básico vs. Plan Avanzado (RAG). Actualización dinámica del perfil y habilitación de funciones premium.

---

## 🚀 Instalación y Configuración Local

Sigue estos pasos para ejecutar el proyecto en tu máquina:

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/TU_USUARIO/tiza-ia.git
   cd tiza-ia

2. **Crear y activar el entorno virtual:**
    ```bash
    python -m venv venv
    # En Windows:
    venv\Scripts\activate
    # En Mac/Linux:
    source venv/bin/activate

3. **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt

4. **Configurar Variables de Entorno:**
    Crea un archivo .env en la raíz del proyecto y agrega lo siguiente (reemplaza con tus credenciales):

    SECRET_KEY=tu_clave_secreta_de_django
    DEBUG=True
    DB_NAME=tiza_db
    DB_USER=postgres
    DB_PASSWORD=tu_contraseña_de_postgres
    DB_HOST=localhost
    DB_PORT=5432
    GEMINI_API_KEY=tu_api_key_de_google
    ENCRYPTION_KEY=tu_llave_fernet_generada
    AUTH0_DOMAIN=tu_dominio.auth0.com
    AUTH0_API_AUDIENCE=https://api.tiza.pro/
    AUTH0_CLIENT_ID=tu_client_id
    AUTH0_CLIENT_SECRET=tu_client_secret

5. **Aplicar migraciones a la base de datos:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate

6. **Crear un superusuario (Admin):**
    ```bash
    python manage.py createsuperuser

7. **Ejecutar el servidor:**
    ```bash
    python manage.py runserver

    Visita http://127.0.0.1:8000/login/ en tu navegador.

## 📸 Capturas de Pantalla
Instrucciones: Crea una carpeta llamada screenshots en la raíz del proyecto y guarda allí las siguientes imágenes. Luego, reemplaza los textos de los enlaces de abajo con los nombres de tus archivos.

Pantalla de Login:
https://screenshots/login.png
Muestra el diseño institucional "Pizarrón" con los colores de Tiza IA.

Dashboard y Chat de IA:
https://screenshots/dashboard_chat.png
Muestra la conversación con Gemini y el panel de historial lateral.

Prueba de Cifrado en Base de Datos:
https://screenshots/pgadmin_cifrado.png
Captura de pgAdmin mostrando la tabla usuarios_mensaje con el texto ilegible (gAAAA...).

Prueba de Roles (Postman):
https://screenshots/postman_403.png
Captura del error 403 en Postman al intentar acceder con el rol de Rector.

Pantalla de Planes:
https://screenshots/planes.png
Muestra la vista de suscripciones con el modelo SaaS.

## 🤖 Desarrollo Asistido por IA

1. Este proyecto fue desarrollado utilizando un enfoque de Pair Programming con IA. La IA se utilizó como un mentor técnico para:
2. Evaluar decisiones arquitectónicas (Python vs. Java).
3. Generar código base para vistas y modelos.
4. Depurar errores complejos (problemas de CSS Flexbox, validación de llaves Auth0, expiración de tokens JWT).
5. Traducir conceptos técnicos a un lenguaje claro para la sustentación.

Desarrollado por [Jhon Alejandro Piedrahita] y [María José González] para la clase de Fundamentos de Programación Web.