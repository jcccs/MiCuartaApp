# API de Animales (`mi-cuarta-api`)

API REST construida con **FastAPI** y conectada a **PostgreSQL en Supabase** mediante `psycopg` para gestionar un catálogo de animales (`nombre`, `habitat`, `peso_kg` e `imagen_url`).

## Autores / Nombres
* **Desarrollado por:** Julio 

## Enlaces del proyecto
* **API (despliegue / local):** `[Añade aquí la URL de tu API desplegada, ej. https://tu-api.onrender.com]` — En local: `http://127.0.0.1:8000` (Documentación interactiva en `/docs`)
* **Frontend:** `[Añade aquí el enlace a tu frontend si ya lo tienes desplegado o en otro repo]`

## Endpoints principales
* `GET /` — Mensaje de bienvenida.
* `GET /animales` — Lista todos los animales ordenados por `id`.
* `GET /animales/{id}` — Obtiene un animal por su `id`.
* `POST /animales` — Crea un nuevo animal en la base de datos.
* `PUT /animales/{id}` — Actualiza los datos de un animal existente.
* `DELETE /animales/{id}` — Elimina un animal por su `id`.

## Cómo levantar el proyecto al clonarlo

1. **Clonar el repositorio y entrar en la carpeta**
   ```bash
   git clone (https://github.com/jcccs/MiCuartaApp.git)
   cd mi-cuarta-api
