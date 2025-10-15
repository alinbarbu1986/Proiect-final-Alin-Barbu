# Importam clase si funcționalitati necesare
from abc import ABC, abstractmethod

#definim o clasa abstracta de baza ale caror clase copil le vom defini mai jos pentru fiecare echipament in parte
class EchipamentIT(ABC):
    total_echipamente = 0 # variabila globala de clasa folosita ca si contor pentru toate instantele/obiectele create

    def __init__(self, marca, model, id_echipament): # folosim constructorul init cu care initializam atributele instantei/obiectului
        self._marca = marca
        self._model = model
        self.__id = id_echipament
        self._stare = "disponibil"  # implicit
        EchipamentIT.total_echipamente += 1 #incrementam contorul de echipamente la fiecare instantiere
    #atributele marca , model si stare sunt atribute protejate, iar id este privat (name mangling: accesibil intern, nu de la exterior direct)

    #folosim metoda abstracta pentru a forta clasele copil sa implementeze propria descriere
    @abstractmethod
    def descriere(self):
        pass

    # Proprietate pentru stare (getter)
    @property
    def stare(self):
        return self._stare

    # Proprietate pentru stare (setter) cu validare
    @stare.setter
    def stare(self, noua_stare):
        if noua_stare in ["disponibil", "alocat", "defect"]: # Acceptam doar anumite stari valide; altfel ridicam excepție
            self._stare = noua_stare
        else:
            raise ValueError("Stare invalidă.")

    # Metoda de clasa pentru a obține numărul total de echipamente
    @classmethod
    def total(cls):
        return cls.total_echipamente

    @property # Getter pentru id (nu există setter, deci id-ul este efectiv readonly)
    def id(self):
        return self.__id

    @property # Getter pentru marca (nu există setter, deci marca este efectiv readonly)
    def marca(self):
        return self._marca

    @property  # Getter pentru model (nu există setter, deci modelul este efectiv readonly)
    def model(self):
        return self._model


class Laptop(EchipamentIT):
    def __init__(self, marca, model, id_echipament,extra_laptop): # Apelez constructorul părinte pentru a initializa marca, model, id si stare
        super().__init__(marca, model, id_echipament) # Aici stochez proprietatea specifică laptopului
        self.extra_laptop = extra_laptop

    def descriere(self):
        return f"Laptop {self.marca} {self.model} cu specificatia: {self.extra_laptop}"
        # Implementare concretă a metodei abstracte: întoarce un text descriptiv despre Laptop

class Monitor(EchipamentIT):
    def __init__(self, marca, model, id_echipament, extra_monitor):  # Apelez constructorul părinte pentru a initializa marca, model, id si stare
        super().__init__(marca, model, id_echipament)  # Aici stochez proprietatea specifică monitorului
        self.extra_monitor = extra_monitor

    def descriere(self):
        return f"Monitor {self.marca} {self.model} cu specificatia: {self.extra_monitor}\""
        # Implementare concretă a metodei abstracte: întoarce un text descriptiv despre Monitor

class Casti(EchipamentIT):
    def __init__(self, marca, model, id_echipament, extra_casti): # Apelez constructorul părinte pentru a initializa marca, model, id si stare
        super().__init__(marca, model, id_echipament) # Aici stochez proprietatea specifică, Casti
        self.extra_casti = extra_casti

    def descriere(self):

        return f"Casti  {self.marca} {self.model} cu specificatia: {self.extra_casti}"
        # Implementare concretă a metodei abstracte: intoarce un text descriptiv despre Casti

class Mouse(EchipamentIT):
    def __init__(self, marca, model, id_echipament, extra_mouse): # Apelez constructorul părinte pentru a initializa marca, model, id si stare
        super().__init__(marca, model, id_echipament) # Aici stochez proprietatea specifică Mouse
        self.extra_mouse = extra_mouse

    def descriere(self):
        return f"Mouse {self.marca} {self.model} cu specificatia: {self.extra_mouse}"
        # Implementare concretă a metodei abstracte: întoarce un text descriptiv despre Mouse