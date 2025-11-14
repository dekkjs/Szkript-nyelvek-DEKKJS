import csv
from kb_models import KBTransaction


def kb_szamol_osszeg(tranzakciok):
    total = 0
    for t in tranzakciok:
        total += t.osszeg
    return total


def kb_szur_kategoria_szerint(tranzakciok, kategoria):
    eredmeny = []
    for t in tranzakciok:
        if t.kategoria == kategoria:
            eredmeny.append(t)
    return eredmeny


def kb_ment_csv(fajlnev, tranzakciok):
    with open(fajlnev, "w", newline="", encoding="utf-8") as f:
        iro = csv.writer(f, delimiter=";")
        iro.writerow(["datum", "kategoria", "osszeg"])
        for t in tranzakciok:
            iro.writerow([t.datum, t.kategoria, t.osszeg])


def kb_betolt_csv(fajlnev):
    tranzakciok = []
    try:
        with open(fajlnev, "r", newline="", encoding="utf-8") as f:
            olvaso = csv.reader(f, delimiter=";")
            next(olvaso, None)
            for sor in olvaso:
                if len(sor) != 3:
                    continue
                datum, kategoria, osszeg_str = sor
                try:
                    osszeg = int(osszeg_str)
                except ValueError:
                    continue
                t = KBTransaction(datum, kategoria, osszeg)
                tranzakciok.append(t)
    except FileNotFoundError:
        pass
    return tranzakciok
