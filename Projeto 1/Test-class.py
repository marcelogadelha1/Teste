class Camera:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.ligada = False
        self.gravando = False

    def ligar(self):
        if not self.ligada:
            self.ligada = True
            print(f"Câmera {self.marca} {self.modelo} ligada.")
        else:
            print("A câmera já está ligada.")

    def desligar(self):
        if self.ligada:
            if self.gravando:
                self.parar_gravacao()
            self.ligada = False
            print(f"Câmera {self.marca} {self.modelo} desligada.")
        else:
            print("A câmera já está deligada.")
            