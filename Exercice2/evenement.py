import uuid
from exceptions.capacite_depassee_exception import CapaciteDepasseeException
from exceptions.nombre_invalide_exception import NombreInvalideException
from exceptions.nom_client_invalide_exception import NomClientInvalideException
from logger import Logger

class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0
        self.file_attente = []  
        self.logger = Logger("reservations_log.txt")  

    def reserver(self, nom_client, nb_places):
        try:
            if not nom_client.strip():
                raise NomClientInvalideException("Nom du client requis.")
            if nb_places <= 0:
                raise NombreInvalideException("Nombre de places invalide.")
            if self.places_reservees + nb_places > self.capacite:
                raise CapaciteDepasseeException("Capacité dépassée.")

            self.places_reservees += nb_places
            client_id = str(uuid.uuid4())[:8]  
            message = f" Réservation confirmée pour {nom_client} ({nb_places} places) — ID: {client_id}"
            print(message)
            self.logger.log(message)

        except CapaciteDepasseeException as e:
            client_id = str(uuid.uuid4())[:8]
            attente_msg = f" Capacité atteinte — {nom_client} ajouté à la file d’attente (ID: {client_id})"
            self.file_attente.append((client_id, nom_client, nb_places))
            print(attente_msg)
            self.logger.log(attente_msg)

        except Exception as e:
            erreur_msg = f" Erreur : {e}"
            print(erreur_msg)
            self.logger.log(erreur_msg)

    def afficher(self):
        print(f"\n Événement: {self.nom}")
        print(f"Places réservées: {self.places_reservees}/{self.capacite}")
        print("\n File d’attente:")
        if self.file_attente:
            for id_client, nom, nb in self.file_attente:
                print(f"  • [{id_client}] {nom} — {nb} places")
        else:
            print("  Aucune réservation en attente.")
