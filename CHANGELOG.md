# Changelog

Todos los cambios relevantes de este proyecto se documentan en este archivo.

El formato se basa en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y el proyecto sigue [Versionado Semántico](https://semver.org/lang/es/).

## [Sin publicar]

### Planificado
- Variantes **Básica** y **Premium** de la aplicación.

## [1.0.0] - 2026-11-30

### Agregado
- Código importado de [gestion-practica3-django](https://github.com/dmoinap/gestion-practica3-django)
  (derivado de [Django-App-Base](https://github.com/FragmentosTemporales/Django-App-Base)),
  sin su historial de git.
- `build.sh` para Render: instala dependencias, ejecuta `collectstatic` y `migrate`.
- `gunicorn` y `whitenoise` en `requirements.txt`; WhiteNoise sirve los estáticos en producción.
- Pipeline `.github/workflows/ci-cd.yml` con los jobs `build-test` (check, pruebas con reporte y
  artefacto descargable) y `deploy` (deploy hook de Render, solo en push a `main`).
- `CHANGELOG.md` y `.gitattributes` (scripts `.sh` con fin de línea LF).

### Cambiado
- `app/environ.py`: `SECRET_KEY`, `DEBUG` y `ALLOWED_HOSTS` desde variables de entorno con valores
  por defecto para desarrollo; sin variables `DB_*` se usa SQLite.
- `settings.py`: soporte de `RENDER_EXTERNAL_HOSTNAME` en `ALLOWED_HOSTS` y `CSRF_TRUSTED_ORIGINS`.
- README: créditos, convención de ramas (`feature/*`) y de commits (`feat`/`fix`/`test`/`docs`),
  CI/CD y despliegue.

### Eliminado
- `.github/workflows/ci.yml` (reemplazado por `ci-cd.yml`).
- `psycopg2` de `requirements.txt` (se mantiene `psycopg2-binary`, que no requiere compilar).
