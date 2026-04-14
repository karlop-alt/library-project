# Sistema de Biblioteca con Django 5.x

Proyecto web completo para administrar una biblioteca con Django 5.x, SQLite, Bootstrap 5 y panel de administración.

## Funcionalidades

- CRUD completo para `Libro`, `Socio` y `Prestamo`
- Vistas basadas en clases (Class-Based Views)
- Búsqueda y filtros
- Panel de administración de Django configurado
- Base de datos SQLite
- Plantillas con Bootstrap 5

## Modelos

- **Libro**: título, autor, isbn, año, disponible
- **Socio**: nombre, email, teléfono
- **Prestamo**: libro, socio, fecha_préstamo, fecha_devolución

## Requisitos previos en macOS

1. Verifica que tengas Python 3.10 o superior:
   ```bash
   python3 --version
   ```
2. Si no lo tienes, instálalo con Homebrew:
   ```bash
   brew install python
   ```

## Ejecución paso a paso desde cero en macOS

1. Descarga o descomprime este proyecto.
2. Abre Terminal y entra a la carpeta del proyecto:
   ```bash
   cd ruta/al/proyecto/library_project
   ```
3. Crea el entorno virtual:
   ```bash
   python3 -m venv .venv
   ```
4. Activa el entorno virtual:
   ```bash
   source .venv/bin/activate
   ```
5. Actualiza pip:
   ```bash
   python -m pip install --upgrade pip
   ```
6. Instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
7. Aplica migraciones:
   ```bash
   python manage.py migrate
   ```
8. Crea un superusuario para el panel admin:
   ```bash
   python manage.py createsuperuser
   ```
9. Inicia el servidor:
   ```bash
   python manage.py runserver
   ```
10. Abre en tu navegador:
   - Aplicación: `http://127.0.0.1:8000/`
   - Administración: `http://127.0.0.1:8000/admin/`

## Estructura principal

```text
library_project/
├── biblioteca/
├── catalogo/
├── templates/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

## Comandos útiles

### Crear migraciones nuevas si cambias modelos
```bash
python manage.py makemigrations
python manage.py migrate
```

### Ejecutar pruebas básicas del proyecto
```bash
python manage.py check
```

## Notas

- SQLite ya viene configurado por defecto en Django.
- Bootstrap 5 se carga mediante CDN para simplificar la ejecución.
- El admin ya está configurado para buscar y filtrar registros.

Prueba de rama feature/crud-libros para flujo de trabajo en Git.