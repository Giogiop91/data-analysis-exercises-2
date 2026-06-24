#creiamo una classe oggetto che si adatta ad allo studente
class Studente:
    #Nella definizione dei metodi della classe, incluso __init__, il primo argomento
    #deve essere self, un riferimento all’istanza che è poi passato implicitamente
    #all’atto dell’invocazione del metodo
    def __init__(self, scuola, sezione, classe, cognome, nome, materia):
        # definiamo tutte le variabili privati con __ doppio underscore dopo self. e nome variabile
        self.__scuola = scuola
        self.__sezione = sezione
        self.__classe = classe
        self.__cognome = cognome
        self.__nome = nome
        self.__materia = materia
        self.__voti = []
    
    #creiamo i metodo getter per poter prendere la variabile dalla classe oggetto
    def get_scuola(self):
        return self.__scuola
    #creiamo i metodo setter per poter prendere la variabile dalla classe oggetto
    def set_scuola(self, nuova_scuola):
        self.__scuola = nuova_scuola

    def get_sezione(self):
        return self.__sezione
    def set_sezione(self, nuova_sezione):
        self.__sezione = nuova_sezione
        
    def get_classe(self):
        return self.__classe
    def set_classe(self, nuova_classe):
        self.__classe = nuova_classe

    def get_cognome(self):
        return self.__cognome
    def set_cognome(self, nuovo_cognome):
        self.__cognome = nuovo_cognome

    def get_nome(self):
        return self.__nome
    def set_nome(self, nuovo_nome):
        self.__nome = nuovo_nome
        
    def get_materia(self):
        return self.__materia
    def set_materia(self, nuova_materia):
        self.__materia = nuova_materia
        
    # facciamo un metodo aggiungi voto per usare append proprità che agigunge un voto all'array
    def aggiungi_voto(self, voto):
        self.__voti.append(voto)
        
    # facciamo la media creando un metodo 
    def media(self):
        return sum(self.__voti) / len(self.__voti)