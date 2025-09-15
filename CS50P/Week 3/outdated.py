meses = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]

while True:
    date = input("Date: ").strip()
    try:
         mes, dia, año = date.split("/")
         if (int(mes) <= 12) and (int(dia) <= 31):
              break
    except:
          try:
              mes_viejo, dia_viejo, año = date.split(" ")
              for i in range(len(meses)):
                   if mes_viejo == meses[i]:
                        mes = i + 1

              if "," in dia_viejo:
                   dia = dia_viejo.removesuffix(",")
              if (int(mes) <= 12) and (int(dia) <= 31):
                   break
          except:
               pass

print(f"{año}-{int(mes):02}-{int(dia):02}")
