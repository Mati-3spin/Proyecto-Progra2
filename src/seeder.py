from datetime import datetime, timedelta

import crud
from conexion import Session
from modelo import Categoria, Cliente, Equipo, Arriendo


CATEGORIAS = [
    ("Tenis", "Raquetas, pelotas y accesorios de tenis"),
    ("Fútbol", "Pelotas, conos y equipamiento de fútbol"),
    ("Ciclismo", "Cascos, bicicletas y accesorios"),
    ("Natación", "Gafas, tablas y aletas"),
]

EQUIPOS = [
    ("Raqueta Wilson Pro", "Tenis", 4500, 6, "raqueta"),
    ("Raqueta Head Titanium", "Tenis", 3800, 4, "raqueta"),
    ("Pelota Adidas Tango", "Fútbol", 2500, 10, "pelota_futbol"),
    ("Pelota Nike Flight", "Fútbol", 2800, 8, "pelota_futbol"),
    ("Casco Giro Sport", "Ciclismo", 3500, 5, "casco"),
    ("Casco Specialized", "Ciclismo", 4200, 3, "casco"),
    ("Tabla de natación Arena", "Natación", 1500, 12, "otro"),
]

CLIENTES = [
    ("Juan Pérez", "jperez@ejemplo.cl", "+56 912345678"),
    ("María González", "mgonzalez@ejemplo.cl", "+56 987654321"),
    ("Carlos Soto", "csoto@ejemplo.cl", "+56 955443322"),
    ("Ana Rivas", "arivas@ejemplo.cl", "+56 966778899"),
]


def _esta_vacia():
    with Session() as session:
        return session.query(Categoria).count() == 0


def sembrar(forzar=False):
    if not forzar and not _esta_vacia():
        return False, "La base de datos ya tiene datos. Use forzar=True para agregar más."

    for nombre, descripcion in CATEGORIAS:
        crud.crear_categoria(nombre, descripcion)

    with Session() as session:
        mapa_categorias = {c.nombre: c.id for c in session.query(Categoria).all()}

    for nombre, categoria, precio, stock, tipo in EQUIPOS:
        categoria_id = mapa_categorias.get(categoria)
        if categoria_id is not None:
            crud.crear_equipo(nombre, categoria_id, precio, stock, tipo=tipo)

    for nombre, correo, telefono in CLIENTES:
        crud.crear_cliente(nombre, correo, telefono)

    with Session() as session:
        equipos = {e.nombre: e.id for e in session.query(Equipo).all()}
        clientes = {c.correo: c.id for c in session.query(Cliente).all()}

    ahora = datetime.now()
    arriendos = [
        ("Raqueta Wilson Pro", "jperez@ejemplo.cl", 2, 3),
        ("Pelota Adidas Tango", "mgonzalez@ejemplo.cl", 3, 1),
        ("Casco Giro Sport", "csoto@ejemplo.cl", 1, 2),
        ("Raqueta Head Titanium", "arivas@ejemplo.cl", 1, 4),
        ("Pelota Nike Flight", "jperez@ejemplo.cl", 2, 2),
        ("Casco Specialized", "mgonzalez@ejemplo.cl", 1, 5),
        ("Raqueta Wilson Pro", "arivas@ejemplo.cl", 1, 1),
    ]
    formato = "%Y-%m-%d %H:%M"
    for nombre_equipo, correo, cantidad, dias in arriendos:
        equipo_id = equipos.get(nombre_equipo)
        cliente_id = clientes.get(correo)
        if equipo_id and cliente_id:
            inicio = ahora.strftime(formato)
            fin = (ahora + timedelta(days=dias)).strftime(formato)
            crud.crear_arriendo(equipo_id, cliente_id, inicio, fin, cantidad)

    with Session() as session:
        primeros = [a.id for a in session.query(Arriendo).order_by(Arriendo.id).limit(2).all()]
    for id_arriendo in primeros:
        crud.devolver_arriendo(id_arriendo)

    return True, "Datos de ejemplo cargados."


if __name__ == "__main__":
    from crear_tabla import crear_tablas
    crear_tablas()
    ok, mensaje = sembrar()
    print(mensaje)
