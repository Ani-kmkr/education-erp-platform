from database.database import engine

try:
    connection = engine.connect()
    print("Connection to the database was successful!")
    connection.close()
except Exception as e:
    print("connection to the database failed.")
    print(e)