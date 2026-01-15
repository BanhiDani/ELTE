def beolvas():
    k = int(0)
    szekvencia = []
    lista =[]
    alap = []
    osszes = []
    fordulas = []
    i = 0
    betuk = ["A", "G", "T", "C"]
    minden = []


    with open("be2.txt", "r", encoding="UTF-8") as f:
        alap.append(f.readline().strip().split(" "))
        k = int(alap[0][1])
        osszes = f.readlines()
        f.close()


    while i < len(osszes):
        lista.append(osszes[i].strip())
        i += 1


    i = 0
    while i < len(lista):
        if len(lista[i]) >= k:
            szekvencia.append(lista[i][:k])
        i += 1
    return szekvencia


def szotar_eloallit(szl):
    szotar = {}
    i = 0
    while i < len(szl):
        if szl[i] in szotar:
            szotar[szl[i]] += 1
        else: 
            szotar[szl[i]] = 1
        i += 1
    return szotar

def kivalasztas():
    szl = beolvas()
    szotar = szotar_eloallit(szl)

    max_ertek = 0
    max_hely = ""
    for kulcs in szotar:
        if szotar[kulcs] > max_ertek:
            max_ertek = szotar[kulcs]
            max_hely = kulcs

    print(max_hely, max_ertek)
    return max_hely, max_ertek

def fajl_kiiras(max_hely, max_ertek):
    with open("eredmeny.txt", "w", encoding="UTF-8") as f:
        f.write(f"{max_hely}\n{max_ertek}")
        f.close()