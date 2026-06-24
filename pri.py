class Quarto:
    def __init__(self, id_quarto, tipo, diaria):
        self.id = id_quarto
        self.tipo = tipo
        self.diaria = diaria
        self.disponivel = True

    def exibir(self):
        """Exibe as informações do quarto."""
        status = "Disponível" if self.disponivel else "Reservado"
        print(f"Quarto ID: {self.id}")
        print(f"Tipo: {self.tipo}")
        print(f"Diária: R$ {self.diaria:.2f}")
        print(f"Status: {status}")
        print("-" * 30)

    def reservar(self):
        """Reserva o quarto se estiver disponível."""
        if self.disponivel:
            self.disponivel = False
            print(f"Quarto {self.id} reservado com sucesso!")
        else:
            print(f"Quarto {self.id} não está disponível para reserva.")

    def liberar(self):
        """Libera o quarto (torna disponível novamente)."""
        if not self.disponivel:
            self.disponivel = True
            print(f"Quarto {self.id} liberado com sucesso!")
        else:
            print(f"Quarto {self.id} já está disponível.")

    def alterar_diaria(self, nova_diaria):
        """Altera o valor da diária do quarto."""
        if nova_diaria > 0:
            self.diaria = nova_diaria
            print(f"Diária do quarto {self.id} alterada para R$ {nova_diaria:.2f}")
        else:
            print("Valor da diária deve ser maior que zero.")