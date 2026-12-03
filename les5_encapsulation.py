# ---------- De class Student ----------
class Student:
    def __init__(self, naam, leeftijd):
        self.naam = naam            # gewoon attribuut: iedereen mag erbij
        self._leeftijd = leeftijd   # met underscore: "pas dit liever niet direct aan"

    # GETTER: geeft de leeftijd veilig terug
    def get_leeftijd(self):
        return self._leeftijd

    # SETTER: past de leeftijd aan, maar controleert eerst (validatie)
    def set_leeftijd(self, nieuwe_leeftijd):
        # Check 1: niet negatief
        if nieuwe_leeftijd < 0:
            print("Leeftijd mag niet negatief zijn!")
            return   # stop hier, de leeftijd blijft zoals hij was

        # Oefening 1: Check 2: niet boven 130
        if nieuwe_leeftijd > 130:
            print("Leeftijd mag niet boven 130 zijn!")
            return   # ook hier stoppen we, niks wordt aangepast

        # alle checks goed? Dan pas slaan we de nieuwe leeftijd op
        self._leeftijd = nieuwe_leeftijd

    # Oefening 2: de student wordt een jaar ouder
    def verjaar(self):
        huidige = self.get_leeftijd()   # 1. lees de leeftijd met de getter
        nieuwe = huidige + 1            # 2. tel er 1 bij op
        self.set_leeftijd(nieuwe)       # 3. zet hem terug via de setter (dus mét controle)


# Stap 5: testen
s1 = Student("Ali", 19)

print(s1.get_leeftijd())   # 19
s1.set_leeftijd(20)
print(s1.get_leeftijd())   # 20

s1.set_leeftijd(-5)        # foute waarde: krijgt een melding
print(s1.get_leeftijd())   # nog steeds 20

s1.set_leeftijd(200)       # te hoog: krijgt een melding
print(s1.get_leeftijd())   # nog steeds 20

s1.verjaar()               # Ali wordt een jaar ouder
print(s1.get_leeftijd())   # 21