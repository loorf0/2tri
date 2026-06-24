class Quarto:
    def __init__(self, id_quarto: int, tipo: str, diaria: float):
        self.id = id_quarto
        self.tipo = tipo
        self.diaria = diaria
        self.disponivel = True  # Inicia sempre como disponível

    def exibir_detalhes(self):
        """Exibe todos os dados do quarto de forma clara e organizada."""
        status = "Disponível" if self.disponivel else "Ocupado"
        print(f"{'='*40}")
        print(f"Quarto ID: {self.id}")
        print(f"Tipo: {self.tipo}")
        print(f"Diária: R$ {self.diaria:.2f}")
        print(f"Status: {status}")
        print(f"{'='*40}\n")

    def reservar(self):
        """Reserva o quarto se estiver disponível."""
        if self.disponivel:
            self.disponivel = False
            print(f"✅ Quarto {self.id} reservado com sucesso!")
        else:
            print(f"❌ Quarto {self.id} não está disponível para reserva.")

    def liberar(self):
        """Libera o quarto se estiver ocupado."""
        if not self.disponivel:
            self.disponivel = True
            print(f" Quarto {self.id} liberado com sucesso!")
        else:
            print(f" Quarto {self.id} já está disponível.")

    def alterar_preco(self, novo_preco: float):
        """Altera o valor da diária do quarto."""
        if novo_preco > 0:
            self.diaria = novo_preco
            print(f" Preço da diária do quarto {self.id} alterado para R$ {novo_preco:.2f}")
        else:
            print("❌ O preço deve ser maior que zero.")