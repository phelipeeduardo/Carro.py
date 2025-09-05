class carro:
    marca = ""
    modelo = ""
    ano = 0
    cor = ""

    def buzinar(self):
        print("Bi-Bi")
    def ligar(self):
        print("PHAM PHAM BRRRRRRR.....")
    def acelerar(self):
        print("VRAAAAAAAAAAAAAAAM VRAAAAAAAAAAAAAAAAAAM VRAAAM VRAAA RIIIIIIIIIIIIIIIIII VARM VRAM VRAM VRAM VRAAAAAAAAAAAAAAAAAAAAAM")
    def freiar(self):
        print("RIRIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIIII")
    def desligar(self):
        print("TCHUUUUUUU")

c1 = carro()
c1.marca = "Nissan"
c1.modelo = "Nissan GT3"
c1.ano = 2006
c1.cor = "Verde"

print("Carro: ", c1.marca, "-", c1.modelo, 
    " Ano:", c1.ano, "Cor:", c1.cor)
c1.ligar()
c1.buzinar()
c1.acelerar()
c1.freiar()
c1.desligar(
