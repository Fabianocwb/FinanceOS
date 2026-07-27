from configuracao import carregar_configuracao

def versao_pro():
    config = carregar_configuracao()
    return config["versao"] == "PRO"