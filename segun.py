# ====================== QUARTO - Versão com Funções ======================

def criar_quarto(id_quarto, tipo, diaria):
    """Cria um novo quarto como dicionário"""
    return {
        "id": id_quarto,
        "tipo": tipo,
        "diaria": diaria,
        "disponivel": True
    }


def exibir(quarto):
    """Exibe as informações do quarto"""
    status = "Disponível" if quarto["disponivel"] else "Reservado"
    print(f"Quarto ID: {quarto['id']}")
    print(f"Tipo: {quarto['tipo']}")
    print(f"Diária: R$ {quarto['diaria']:.2f}")
    print(f"Status: {status}")
    print("-" * 30)


def reservar(quarto):
    """Reserva o quarto se estiver disponível"""
    if quarto["disponivel"]:
        quarto["disponivel"] = False
        print(f"Quarto {quarto['id']} reservado com sucesso!")
    else:
        print(f"Quarto {quarto['id']} não está disponível.")


def liberar(quarto):
    """Libera o quarto (torna disponível novamente)"""
    if not quarto["disponivel"]:
        quarto["disponivel"] = True
        print(f"Quarto {quarto['id']} liberado com sucesso!")
    else:
        print(f"Quarto {quarto['id']} já está disponível.")


def alterar_diaria(quarto, nova_diaria):
    """Altera o valor da diária do quarto"""
    if nova_diaria > 0:
        quarto["diaria"] = nova_diaria
        print(f"Diária do quarto {quarto['id']} alterada para R$ {nova_diaria:.2f}")
    else:
        print("Valor da diária deve ser maior que zero.")


# ====================== EXEMPLO DE USO ======================

if __name__ == "__main__":
    # Criando um quarto
    quarto101 = criar_quarto(101, "Standard", 150.00)
    
    print("=== Informações iniciais ===")
    exibir(quarto101)
    
    reservar(quarto101)
    exibir(quarto101)
    
    alterar_diaria(quarto101, 180.00)
    exibir(quarto101)
    
    liberar(quarto101)
    exibir(quarto101)