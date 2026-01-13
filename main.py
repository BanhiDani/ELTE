k = int(0)
szekvencia = []
lista =[]
alap = []
osszes = []
fordulas = []
i = 0
betuk = ["A", "G", "T", "C"]
minden = []


with open("be1.txt", "r", encoding="UTF-8") as f:
    alap.append(f.readline().strip().split(" "))
    k = int(alap[0][1])
    osszes = f.readlines()
    f.close()


while i < len(osszes):
    lista.append(osszes[i].strip())
    i += 1


i = 0
while i < len(lista):
    szekvencia.append(lista[i][:k])
    i += 1

i = 0
while i < 24:
    



