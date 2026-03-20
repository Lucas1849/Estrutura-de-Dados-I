class Aluno:
    def __init__(self, matricula, nota1, nota2, nota3):
        self.matricula = matricula
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.media = (self.nota1 + self.nota2 + self.nota3)/3
    def getMedia(self):
        return self.media

    def getMatricula(self):
        return self.matricula

    def getAprovacao(self):
        if self.media >= 6:
            return "Aprovado"
        else:
            return "Reprovado"

aluno1 = Aluno(input("Nome: "),float(input("Nota1: ")),float(input("Nota2: ")),float(input("Nota3: ")))
aluno2 = Aluno(input("Nome: "),float(input("Nota1: ")),float(input("Nota2: ")),float(input("Nota3: ")))
aluno3 = Aluno(input("Nome: "),float(input("Nota1: ")),float(input("Nota2: ")),float(input("Nota3: ")))
aluno4 = Aluno(input("Nome: "),float(input("Nota1: ")),float(input("Nota2: ")),float(input("Nota3: ")))

medias = [aluno1.getMedia(),aluno2.getMedia(),aluno3.getMedia(),aluno4.getMedia()]

print(f'O aluno com a maior média é {max(medias)}')
print(f'O aluno com menor média é {min(medias)}')
print(f'{aluno1.getMatricula()}: {aluno1.getAprovacao()}')
print(f'{aluno2.getMatricula()}: {aluno2.getAprovacao()}')
print(f'{aluno3.getMatricula()}: {aluno3.getAprovacao()}')
print(f'{aluno4.getMatricula()}: {aluno4.getAprovacao()}')
