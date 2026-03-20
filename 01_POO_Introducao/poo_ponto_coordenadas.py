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


ponto34 = Point(7,6)
print(ponto34.getx())
print(ponto34.gety())
print(ponto34.distanciadaOrigem())