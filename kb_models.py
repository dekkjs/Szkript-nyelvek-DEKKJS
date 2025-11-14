class KBTransaction:
    def __init__(self, datum, kategoria, osszeg):
        self.datum = datum
        self.kategoria = kategoria
        self.osszeg = osszeg

    def kb_formazott_sor(self):
        return f"{self.datum} - {self.kategoria}: {self.osszeg} Ft"
