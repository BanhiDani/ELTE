import fuggvenyek
import time

start = time.perf_counter()
eredmeny1, eredmeny2 = fuggvenyek.kivalasztas()
fuggvenyek.fajl_kiiras(eredmeny1, eredmeny2)
end = time.perf_counter()

print(end - start)

