from database import conectar


def listar_categorias():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, nome, natureza
        FROM categoria
        ORDER BY nome
    """)

    categorias = cursor.fetchall()

    cursor.close()
    conexao.close()

    return categorias


def buscar_categoria_por_id(id_categoria):
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, nome, natureza
        FROM categoria
        WHERE id = %s
    """, (id_categoria,))

    categoria = cursor.fetchone()

    cursor.close()
    conexao.close()

    return categoria