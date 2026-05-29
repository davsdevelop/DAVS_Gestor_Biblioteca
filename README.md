# DAVS Gestor Biblioteca

Sistema web de gestión de bibliotecas desarrollado con el framework **Django**. Este proyecto implementa una arquitectura sólida basada en el patrón MVT (Model-View-Template) y destaca por su base de datos estrictamente relacional y el manejo seguro del flujo de datos en el frontend.

## 🚀 Características y Arquitectura

* **Diseño Relacional de Base de Datos:** Los modelos están vinculados mediante Claves Foráneas (`ForeignKey`). Los préstamos se asocian de manera estricta a entidades reales de `Libros` y `Socios`, garantizando la integridad referencial y evitando datos huérfanos.
* **Patrón PRG (Post/Redirect/Get):** El sistema de vistas previene el reenvío accidental de formularios utilizando redirecciones limpias y el sistema nativo de `messages` de Django para notificar al usuario.
* **Formularios Inteligentes (`ModelForm`):** Validación y persistencia de datos automatizada y vinculada directamente a la capa de modelos, reduciendo el código repetitivo (boilerplate) en las vistas.
* **Interfaz de Usuario Personalizada:** Diseño limpio, responsivo y moderno, sin depender de pesados frameworks CSS externos, utilizando variables CSS y Flexbox.

## 🛠️ Stack Tecnológico

* **Framework:** Django 6.x
* **Lenguaje:** Python 3
* **Base de Datos:** SQLite3
* **Frontend:** HTML5, CSS3 (Custom Variables & Flexbox)

## ⚙️ Instalación y Despliegue Local

Sigue estos pasos para probar el proyecto en tu entorno de desarrollo:

### 1. Clonar el repositorio
\`\`\`bash
git clone https://github.com/davsdevelop/DAVS_Gestor_Biblioteca.git
cd DAVS_Gestor_Biblioteca
\`\`\`

### 2. Configurar el Entorno Virtual
\`\`\`bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
\`\`\`

### 3. Aplicar Migraciones (Sincronizar Base de Datos)
\`\`\`bash
python manage.py migrate
\`\`\`

### 4. (Opcional) Crear un Superusuario
Para acceder al panel de administración de Django y gestionar los datos directamente:
\`\`\`bash
python manage.py createsuperuser
\`\`\`

### 5. Iniciar el Servidor
\`\`\`bash
python manage.py runserver
\`\`\`
La aplicación estará disponible en \`http://127.0.0.1:8000/\`.

---
*Desarrollado por **Diego Videla Silva***