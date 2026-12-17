from fastapi.testclient import TestClient
from main import app
cliente = TestClient(app)
def test_crear_y_listar():
    respuesta = cliente.post("/tareas", json={"titulo": "Estudiar FastAPI"})
    assert respuesta.status_code == 201
    tarea = respuesta.json()
    assert tarea["titulo"] == "Estudiar FastAPI"
    assert tarea["hecha"] is False
    lista = cliente.get("/tareas").json()
    assert tarea in lista
def test_buscar_por_id():
    respuesta = cliente.post(
        "/tareas",
        json={"titulo": "Aprender FastAPI"}
    )
    tarea = respuesta.json()
    consulta = cliente.get(
        f"/tareas/{tarea['id']}"
    )
    assert consulta.status_code == 200
    resultado = consulta.json()
    assert resultado["id"] == tarea["id"]
    assert resultado["titulo"] == "Aprender FastAPI"

def test_completar_tarea():
    respuesta = cliente.post(
        "/tareas",
        json={"titulo": "Aprender PUT"}
    )
    tarea = respuesta.json()
    # Verificamos estado inicial
    assert tarea["hecha"] is False
    # Primer PUT: False -> True
    actualizacion = cliente.put(
        f"/tareas/{tarea['id']}"
    )
    assert actualizacion.status_code == 200
    resultado = actualizacion.json()
    assert resultado["hecha"] is True
    # Segundo PUT: True -> False
    actualizacion = cliente.put(
        f"/tareas/{tarea['id']}"
    )
    resultado = actualizacion.json()
    assert resultado["hecha"] is False

def test_eliminar_tarea():
    respuesta = cliente.post(
        "/tareas",
        json={"titulo": "Aprender DELETE"}
    )
    tarea = respuesta.json()
    eliminacion = cliente.delete(
        f"/tareas/{tarea['id']}"
    )
    assert eliminacion.status_code == 200
    consulta = cliente.get(
        f"/tareas/{tarea['id']}"
    )
    assert consulta.status_code == 404