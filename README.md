# Práctica GCS — Django + GraphQL + DRF

[![CI/CD](https://github.com/Diana-avila-v/practica-gcs/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/Diana-avila-v/practica-gcs/actions/workflows/ci-cd.yml)

Proyecto universitario de **Gestión de la Configuración de Software**. Aplicación Django con
GraphQL (Graphene) y API REST (Django REST Framework), con integración continua en
GitHub Actions y despliegue continuo en Render.

## 🙏 Créditos

Este repositorio parte del código de otros proyectos; el historial de git se inició de nuevo:

- **Proyecto base:** [dmoinap/gestion-practica3-django](https://github.com/dmoinap/gestion-practica3-django)
  (Django 5.2 + GraphQL + DRF).
- **Proyecto original:** [FragmentosTemporales/Django-App-Base](https://github.com/FragmentosTemporales/Django-App-Base),
  plantilla de la que deriva el proyecto base.

Todo el crédito del código de la aplicación corresponde a sus autores. En este repositorio se
agregaron la configuración por entorno, el despliegue en Render y el pipeline CI/CD
(ver [CHANGELOG.md](CHANGELOG.md)).

## 🌿 Flujo de trabajo (ramas y commits)

### Ramas

| Rama | Uso |
|------|-----|
| `main` | Código estable y desplegado. Cada push dispara el despliegue en Render. |
| `develop` | Integración de funcionalidades terminadas. |
| `feature/<descripcion>` | Una rama por funcionalidad, creada desde `develop` (ej. `feature/variante-premium`). |
| `fix/<descripcion>` | Corrección de errores, creada desde `develop`. |

Flujo: `feature/*` → Pull Request a `develop` → (CI en verde) → Pull Request de `develop` a `main` → despliegue.

### Mensajes de commit

Formato `tipo: descripción breve en imperativo`:

| Tipo | Cuándo usarlo |
|------|---------------|
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de un error |
| `test` | Agregar o modificar pruebas |
| `docs` | Cambios de documentación |
| `ci` / `chore` | Pipeline, configuración o mantenimiento |

Ejemplos: `feat: agregar variante premium`, `fix: corregir cálculo de stock`,
`test: pruebas de API de mensajes`, `docs: actualizar README`.

## 🔄 CI/CD

**Estado del pipeline:** `main` [![CI/CD main](https://github.com/Diana-avila-v/practica-gcs/actions/workflows/ci-cd.yml/badge.svg?branch=main)](https://github.com/Diana-avila-v/practica-gcs/actions/workflows/ci-cd.yml?query=branch%3Amain) · `develop` [![CI/CD develop](https://github.com/Diana-avila-v/practica-gcs/actions/workflows/ci-cd.yml/badge.svg?branch=develop)](https://github.com/Diana-avila-v/practica-gcs/actions/workflows/ci-cd.yml?query=branch%3Adevelop)

El workflow [`.github/workflows/ci-cd.yml`](.github/workflows/ci-cd.yml) se ejecuta en cada push y
Pull Request a `main` y `develop`:

1. **build-test**: instala Python 3.12 y dependencias, ejecuta `python manage.py check`, corre las
   pruebas guardando `test-report.txt` y sube un artefacto descargable con el zip del proyecto y el reporte.
2. **deploy**: solo en push a `main` y si `build-test` pasó. Llama al deploy hook de Render guardado en
   el secret `RENDER_DEPLOY_HOOK`; si el secret no existe, el paso se omite sin fallar.

## ☁️ Despliegue en Render

- **Build Command:** `./build.sh` (instala dependencias, `collectstatic` y `migrate`).
- **Start Command:** `gunicorn app.wsgi:application`
- Los archivos estáticos se sirven con **WhiteNoise**.
- Variables de entorno: `SECRET_KEY`, `DEBUG=False`, `PYTHON_VERSION=3.12.4` y, opcionalmente,
  `ALLOWED_HOSTS` y `DB_NAME`/`DB_USER`/`DB_PASSWORD`/`DB_HOST`/`DB_PORT` para usar PostgreSQL.
  Sin variables `DB_*` se usa SQLite (los datos se pierden en cada despliegue del plan gratuito).

## 📋 Tabla de Contenidos

- [Características](#características)
- [Requisitos Previos](#requisitos-previos)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Uso](#uso)
- [Testing](#testing)
- [API GraphQL](#api-graphql)
- [Modelos de Datos](#modelos-de-datos)
- [Contribuir](#contribuir)
- [Créditos](#-créditos)
- [Flujo de trabajo](#-flujo-de-trabajo-ramas-y-commits)
- [CI/CD](#-cicd)

## ✨ Características

- **Django 5.2.7**: Framework web robusto y escalable
- **GraphQL API**: Implementado con Graphene-Django
- **Base de Datos**: PostgreSQL si hay variables `DB_*`; SQLite en caso contrario
- **Apps Modulares**:
  - `empresa`: Gestión de empresas con RUN único
  - `productos`: Gestión de productos, categorías y relaciones
- **Variables de Entorno**: Configuración segura con Pydantic Settings
- **Tests Unitarios**: Cobertura completa de modelos (26 tests)
- **Admin Panel**: Panel de administración de Django configurado

## 📦 Requisitos Previos

- Python 3.12 (versión usada en CI)
- pip (gestor de paquetes de Python)
- PostgreSQL (opcional, puede usar SQLite)
- Git

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/Diana-avila-v/practica-gcs.git
cd practica-gcs
```

### 2. Crear entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

**Windows (Git Bash):**

```bash
source venv/Scripts/activate
```

**Windows (CMD):**

```cmd
venv\Scripts\activate.bat
```

**Linux/Mac:**

```bash
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

## ⚙️ Configuración

### Variables de Entorno

El proyecto usa `pydantic_settings` (`app/environ.py`). En desarrollo todas las variables son
opcionales; puedes definirlas en el entorno o en un archivo `.env` (nunca se sube al repositorio).

| Variable | Por defecto | Descripción |
|----------|-------------|-------------|
| `SECRET_KEY` | clave insegura de desarrollo | **Obligatoria en producción** |
| `DEBUG` | `True` | Usar `False` en producción |
| `ALLOWED_HOSTS` | `*` | Lista separada por comas |
| `DB_NAME` | (vacío) | Si se define, se usa PostgreSQL |
| `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` | — / — / `localhost` / `5432` | Conexión PostgreSQL |

Ejemplo de `.env` para PostgreSQL:

```env
SECRET_KEY=tu-clave-secreta-aqui
DEBUG=True
DB_NAME=django_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

### Base de Datos

- **Sin variables `DB_*`** → SQLite (`db.sqlite3`), ideal para desarrollo, pruebas y CI.
- **Con `DB_NAME` definida** → PostgreSQL (crear antes la base: `CREATE DATABASE django_db;`).

### Migraciones

1. Crear archivos de migración:
  
```bash
python manage.py makemigrations
```

1. Aplicar migraciones a la base de datos:

```bash
python manage.py migrate
```

### Crear Superusuario

Para acceder al panel de administración:

```bash
python manage.py createsuperuser
```

Sigue las instrucciones en pantalla para crear tu usuario administrador.

## 📁 Estructura del Proyecto

```bash
practica-gcs/
├── .github/workflows/       # Pipeline CI/CD (ci-cd.yml)
├── app/                      # Configuración principal del proyecto
│   ├── models/              # Modelos base compartidos
│   ├── static/              # Archivos estáticos (CSS, JS, imágenes)
│   ├── templates/           # Plantillas HTML base
│   ├── settings.py          # Configuración de Django
│   ├── urls.py              # URLs principales
│   └── schema.py            # Schema principal de GraphQL
├── empresa/                 # App de gestión de empresas
│   ├── models.py            # Modelo Empresa
│   ├── schemas/             # Queries y mutations de GraphQL
│   ├── tests.py             # Tests unitarios
│   └── migrations/          # Migraciones de base de datos
├── productos/               # App de gestión de productos
│   ├── models.py            # Modelos Producto, Categoría, etc.
│   ├── schemas/             # Queries y mutations de GraphQL
│   ├── templates/           # Plantillas específicas
│   ├── tests.py             # Tests unitarios
│   └── migrations/          # Migraciones de base de datos
├── mensajes/                # API REST (DRF) de mensajes
├── build.sh                 # Script de build para Render
├── CHANGELOG.md             # Historial de cambios
├── manage.py                # Script de gestión de Django
├── requirements.txt         # Dependencias del proyecto
└── README.md               # Este archivo
```

## 🎯 Uso

### Ejecutar el Servidor de Desarrollo

```bash
python manage.py runserver
```

El servidor estará disponible en: `http://localhost:8000`

### Acceder al Panel de Administración

1. Navega a: `http://localhost:8000/admin`
2. Inicia sesión con el superusuario creado anteriormente

### Acceder a GraphiQL (GraphQL IDE)

Navega a: `http://localhost:8000/graphql`

## 🧪 Testing

### Ejecutar todos los tests

```bash
python manage.py test
```

### Ejecutar tests con verbosidad

```bash
python manage.py test -v 2
```

### Ejecutar tests de una app específica

```bash
python manage.py test empresa
python manage.py test productos
```

### Ejecutar un test específico

```bash
python manage.py test productos.tests.ProductoModelTest.test_producto_stock_positivo
```

### Cobertura de Tests

El proyecto cuenta con **26 tests unitarios** que cubren:

- ✅ Validación de modelos
- ✅ Relaciones entre entidades
- ✅ Restricciones de base de datos
- ✅ Eliminación en cascada
- ✅ Actualizaciones de datos
- ✅ Campos únicos y opcionales

## 🔌 API GraphQL

### Ejemplos de Queries

#### Listar todas las empresas

```graphql
query {
  allEmpresas {
    id
    nombre
    run
    direccion
    website
    creado
  }
}
```

#### Listar productos con categoría

```graphql
query {
  allProductos {
    id
    nombre
    stock
    puntaje
    categoria {
      id
      nombre
    }
  }
}
```

### Ejemplos de Mutations

#### Crear una empresa

```graphql
mutation {
  createEmpresa(input: {
    nombre: "Mi Empresa"
    run: "12345678-9"
    direccion: "Calle Principal 123"
    website: "https://miempresa.com"
  }) {
    empresa {
      id
      nombre
    }
  }
}
```

#### Crear un producto

```graphql
mutation {
  createProducto(input: {
    nombre: "Nuevo Producto"
    stock: 100
    puntaje: 4.5
    categoriaId: 1
  }) {
    producto {
      id
      nombre
      stock
    }
  }
}
```

## 📊 Modelos de Datos

### Empresa

- `nombre`: CharField (max_length=255)
- `run`: CharField (max_length=20, unique=True)
- `direccion`: CharField (max_length=255)
- `website`: URLField (opcional)
- `creado`: DateTimeField (auto_now_add=True)

### Categoría

- `nombre`: CharField (max_length=255)
- `creado`: DateTimeField (auto_now_add=True)

### Producto

- `nombre`: CharField (max_length=100)
- `stock`: IntegerField
- `puntaje`: FloatField
- `categoria`: ForeignKey → Categoría
- `creado`: DateTimeField (auto_now_add=True)

### EmpresaCategoriaProducto

- `empresa`: ForeignKey → Empresa
- `categoria_producto`: ForeignKey → Categoría
- `creado`: DateTimeField (auto_now_add=True)

## 🛠️ Comandos Útiles de Django

### Crear una nueva app

```bash
python manage.py startapp nombre_app
```

### Abrir shell de Django

```bash
python manage.py shell
```

### Recopilar archivos estáticos

```bash
python manage.py collectstatic
```

### Verificar el proyecto

```bash
python manage.py check
```

### Ver SQL de las migraciones

```bash
python manage.py sqlmigrate app_name 0001
```

## 🤝 Contribuir

1. Crea una rama desde `develop`: `git checkout develop && git checkout -b feature/mi-funcionalidad`
2. Haz commits siguiendo la convención: `git commit -m "feat: agregar mi funcionalidad"`
3. Sube la rama: `git push origin feature/mi-funcionalidad`
4. Abre un Pull Request hacia `develop` y espera a que el CI esté en verde

## 📝 Notas Adicionales

- Asegúrate de que la base de datos existe antes de ejecutar las migraciones
- Las variables de entorno son esenciales para el funcionamiento en producción
- El campo `run` en el modelo Empresa debe ser único
- Los tests se ejecutan en una base de datos temporal separada

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo y comercial.

---

Basado en [gestion-practica3-django](https://github.com/dmoinap/gestion-practica3-django) y [Django-App-Base](https://github.com/FragmentosTemporales/Django-App-Base). **Desarrollado con ❤️ usando Django**
