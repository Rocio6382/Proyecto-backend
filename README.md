# Sistema de Inventario para PyMEs - Backend Django

Aplicación web y API REST desarrollada en Python con Django y Django REST Framework para la gestión integral de inventario de PyMEs (Categorías, Proveedores, Productos, Movimientos de Inventario y Auditoría de Estados).

Este proyecto integra el desarrollo acumulativo del semestre hasta la **Evaluación N.° 4**, incorporando autenticación por sesiones, autorización basada en grupos y permisos (`LoginRequiredMixin` y `PermissionRequiredMixin`), desacoplamiento de credenciales mediante variables de entorno y documentación automática OpenAPI con **Swagger** y **ReDoc**.

---

## Requisitos Previos

- Python 3.10 o superior
- Git
- MySQL / MariaDB (opcional; el proyecto incluye soporte desacoplado para SQLite y MySQL mediante `.env`)

---

## Instrucciones de Instalación y Ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/Rocio6382/Proyecto-backend.git](https://github.com/Rocio6382/Proyecto-backend.git)
   cd Proyecto-backend
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python -m venv ambiente
   # En Windows (PowerShell / CMD):
   ambiente\Scripts\activate
   # En Linux / Mac:
   source ambiente/bin/activate
   ```

3. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno:**
   Copia el archivo de plantilla `.env.example` a un nuevo archivo `.env` en la raíz del proyecto y completa tus valores:
   ```bash
   copy .env.example .env
   ```
   Variables principales en `.env`:
   - `SECRET_KEY`: Clave secreta única de Django.
   - `DEBUG`: `False` (modo producción/seguro) o `True` (desarrollo).
   - `ALLOWED_HOSTS`: `127.0.0.1,localhost`
   - `DB_ENGINE` / `DB_NAME`: Motor y nombre de la base de datos.

5. **Configurar Base de Datos (Opcional para MySQL):**
   Ejecutar el script `script_bd.sql` en el gestor de base de datos para crear la base de datos `pyme_inventario_db`, el usuario `pyme_admin` y asignar sus privilegios.

6. **Aplicar migraciones:**
   ```bash
   python manage.py migrate
   ```

7. **Crear superusuario (para gestión de grupos y permisos):**
   ```bash
   python manage.py createsuperuser
   ```

8. **Iniciar el servidor:**
   ```bash
   python manage.py runserver
   ```

---

## Seguridad, Autenticación y Permisos

- **Autenticación y Sesiones:** Implementada mediante `LoginView`, `LogoutView` (vía método `POST`) y gestión segura de cookies de sesión (`SESSION_COOKIE_AGE`, `SESSION_SAVE_EVERY_REQUEST`, `SESSION_EXPIRE_AT_BROWSER_CLOSE`, `SESSION_COOKIE_HTTPONLY`).
- **Control de Acceso Web:** Todas las vistas CRUD están protegidas mediante `LoginRequiredMixin` y `PermissionRequiredMixin`, verificando los permisos por modelo (`view`, `add`, `change`, `delete`) y retornando error `403 Forbidden` ante permisos insuficientes.
- **Roles y Grupos:** Administrables desde `/admin/` asignando usuarios a grupos con permisos específicos (ej. Administrador total vs. Consulta de solo lectura).
- **Seguridad API REST:** Endpoints protegidos con `SessionAuthentication`, `BasicAuthentication` y `DjangoModelPermissions`.

---

## Endpoints Principales

### Vistas Web y Autenticación
- **Inicio / Dashboard:** `http://127.0.0.1:8000/`
- **Iniciar Sesión:** `http://127.0.0.1:8000/login/`
- **Cerrar Sesión:** `http://127.0.0.1:8000/logout/` (POST)
- **Registro de Usuario:** `http://127.0.0.1:8000/registro/`
- **Panel Admin (Grupos y Permisos):** `http://127.0.0.1:8000/admin/`
- **Módulos CRUD:** `/categorias/`, `/proveedores/`, `/productos/`, `/movimientos/`, `/auditorias/`

### API REST y Documentación OpenAPI (`drf-yasg`)
- **API Root (DRF):** `http://127.0.0.1:8000/api/`
- **Documentación Swagger UI:** `http://127.0.0.1:8000/swagger/`
- **Documentación ReDoc:** `http://127.0.0.1:8000/redoc/`
- **Esquema OpenAPI JSON:** `http://127.0.0.1:8000/swagger.json`