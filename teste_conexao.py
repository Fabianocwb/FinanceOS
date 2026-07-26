from app.database import conectar

conn = conectar()

print("Banco conectado com sucesso!")

conn.close()