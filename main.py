import os

import psycopg
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from psycopg.rows import dict_row
from pydantic import BaseModel

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL is None:
    raise RuntimeError("Falta DATABASE_URL en el archivo .env")


def conectar():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


app = FastAPI()


class Animal(BaseModel):
    nombre: str
    habitat: str
    peso_kg: int
    imagen_url: str | None = None


@app.get("/")
def inicio():
    return {"mensaje": "Hola, FastAPI"}


@app.get("/animales")
def listar():
    with conectar() as conn:
        return conn.execute("SELECT * FROM animales ORDER BY id").fetchall()


@app.get("/animales/{id}")
def buscar(id: int):
    with conectar() as conn:
        animal = conn.execute(
            "SELECT * FROM animales WHERE id = %s", (id,)
        ).fetchone()
    if animal is None:
        raise HTTPException(status_code=404, detail="Ese animal no existe")
    return animal


@app.post("/animales")
def agregar(animal: Animal):
    with conectar() as conn:
        return conn.execute(
            """
            INSERT INTO animales (nombre, habitat, peso_kg, imagen_url)
            VALUES (%s, %s, %s, %s)
            RETURNING *
            """,
            (animal.nombre, animal.habitat, animal.peso_kg, animal.imagen_url),
        ).fetchone()


@app.put("/animales/{id}")
def editar(id: int, datos: Animal):
    with conectar() as conn:
        animal = conn.execute(
            """
            UPDATE animales
            SET nombre = %s, habitat = %s, peso_kg = %s, imagen_url = %s
            WHERE id = %s
            RETURNING *
            """,
            (datos.nombre, datos.habitat, datos.peso_kg, datos.imagen_url, id),
        ).fetchone()
    if animal is None:
        raise HTTPException(status_code=404, detail="Ese animal no existe")
    return animal


@app.delete("/animales/{id}")
def borrar(id: int):
    with conectar() as conn:
        borrado = conn.execute(
            "DELETE FROM animales WHERE id = %s RETURNING id", (id,)
        ).fetchone()
    if borrado is None:
        raise HTTPException(status_code=404, detail="Ese animal no existe")
    return {"mensaje": "Animal borrado"}