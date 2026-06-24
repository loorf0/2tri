from quarto import Quarto

# ==================== TESTE DO SISTEMA ====================

quarto1 = Quarto(101, "Casal", 200.00)

quarto1.exibir_detalhes()

quarto1.reservar()
quarto1.exibir_detalhes()

quarto1.reservar()  # Tentativa de reservar novamente
quarto1.liberar()
quarto1.exibir_detalhes()

quarto1.alterar_preco(250.00)
quarto1.exibir_detalhes()

quarto1.liberar()   # Tentativa de liberar quando já está disponível