from categoria import buscar_categoria_por_id

id_categoria = int(input("Digite o código da categoria: "))

categoria = buscar_categoria_por_id(id_categoria)

if categoria:
    print(f"Código: {categoria[0]}")
    print(f"Nome: {categoria[1]}")
    print(f"Natureza: {categoria[2]}")
else:
    print("Categoria não encontrada.")