class Point:
    def __init__(self, x, y):
        self.cordx = x
        self.cordy = y

    def getx(self):
        return self.cordx
    def gety(self):
        return self.cordy

    def distanciadaOrigem(self):
        return (((self.cordx)**2)+((self.cordy**2)))**0.5

    def reflectx(self):
        ponto3 = Point(0,0)
        ponto3.cordx = self.cordx
        ponto3.cordy = self.cordy * -1
        return ponto3

    def distanciaPonto(self, p2):
        return ((self.cordx - p2.getx()) ** 2 + (self.cordy - p2.gety()) ** 2) ** 0.5

ponto1 = Point(4,7)
ponto2 = Point(3,8)
w = ponto1.reflectx()
print(ponto1.distanciaPonto(ponto2))
print(f"Ponto x: {w.cordx}")
print(f'Ponto y: {w.cordy}')
