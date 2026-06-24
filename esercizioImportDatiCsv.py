#importiamo la libreria
from ClasseStudente import Studente
        
        
filename = "esercizio_voti_itis.csv"

csv_file = open(filename, "r", encoding="latin-1")

lines = csv_file.readlines()[1:] # ignora la prima riga

studenti = []

for line in lines:
    campi = line.rstrip('\n').split(';')

    # prelevo i campi 
    cognome = campi[3]
    nome = campi[4]
    voto = int(campi[6])

    trovato = False
    
    # ciclo l'oggetto studente per aggiungere il voto
    for s in studenti:
        # controllo se esiste già lo studente e aggiungo il voto
        if s.get_cognome() == cognome and s.get_nome() == nome:
            s.aggiungi_voto(voto)
            trovato = True
            break
        
    # se lo studente è nuovo creo un nuovo oggetto studente
    if not trovato:
        nuovo = Studente(
            campi[0],
            campi[1],
            int(campi[2]),
            cognome,
            nome,
            campi[5]
        )
        nuovo.aggiungi_voto(voto)
        studenti.append(nuovo)
        
# chiudere sempre la lettura di un file
csv_file.close()


for s in studenti:
    # bisogna mettere le parentesi dopo media perchè è un metodo
    if s.media() >= 6:
        # bisogna usare il getter perchè abbiamo dichiarato la variabile privata
        print(s.get_cognome(), s.get_nome(), " è promosso " )
    else :
        print(s.get_cognome(), s.get_nome(), " è bocciato " )