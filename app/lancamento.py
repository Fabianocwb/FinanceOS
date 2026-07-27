from database import conectar


def listar_lancamentos():
    conexao = conectar()
    cursor = conexao.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM lancamento
        ORDER BY data, id
    """)

    lancamentos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return lancamentos


def inserir_lancamento(data, descricao, valor, categoria_id, observacao):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO lancamento
        (data, descricao, valor, categoria_id, observacao)
        VALUES (%s, %s, %s, %s, %s)
    """, (data, descricao, valor, categoria_id, observacao))

    conexao.commit()

    cursor.close()
    conexao.close()