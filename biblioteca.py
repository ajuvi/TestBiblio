from db import DB


def consultar_llibres():
    db = DB()

    try:
        sql = "SELECT * FROM Llibre"
        return db.execute_query(sql)

    finally:
        db.tancar()


def consultar_llibres_disponibles():
    db = DB()

    try:
        sql = "SELECT * FROM Llibre WHERE disponible = 1"
        return db.execute_query(sql)

    finally:
        db.tancar()


def insertar_llibre(titol, autor, any_publicacio, disponible):
    db = DB()

    try:
        sql = "INSERT INTO Llibre (titol, autor, any_publicacio, disponible)" \
        " VALUES (%s, %s, %s, %s)"

        params = (titol, autor, any_publicacio, disponible)

        return db.execute_update(sql, params)

    finally:
        db.tancar()
