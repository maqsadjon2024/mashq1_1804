class Talaba:
    def __init__(self, ism, familiya, kurs, universitet):
        self.ism = ism
        self.familiya = familiya
        self.kurs = kurs
        self.universitet = universitet

    def get_fullname(self):
        return f"{self.ism} {self.familiya}"

    def get_info(self):
        return (f"Ism: {self.ism}\n"
                f"Familiya: {self.familiya}\n"
                f"Kurs: {self.kurs}\n"
                f"Universitet: {self.universitet}")


class Kitob:
    def __init__(self, nomi, muallif, sahifa_soni, narxi):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni
        self.narxi = narxi

    def get_summary(self):
        return f"{self.nomi} kitobi, muallifi {self.muallif}, {self.sahifa_soni} sahifadan iborat."

    def is_expensive(self, limit):
        if self.narxi > limit:
            return "Qimmat"
        else:
            return "Arzon"


kitob1 = Kitob("Python asoslari", "Ali Valiyev", 250, 120000)

print(kitob1.get_summary())
print(kitob1.is_expensive(100000))
print(kitob1.is_expensive(150000))
