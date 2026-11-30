from db import DB

db = DB()

def consultar_llibres():
    sql = "SELECT * FROM Llibre"
    return db.execute_query(sql)

def consultar_llibres_disponibles():
    sql = "SELECT * FROM Llibre WHERE disponible = 1"
    return db.execute_query(sql)

def insertar_llibre(titol, autor, any_publicacio, disponible):
    sql = "INSERT INTO Llibre (titol, autor, any_publicacio, disponible) VALUES (%s, %s, %s, %s)"
    params = (titol, autor, any_publicacio, disponible)
    return db.execute_update(sql, params)

