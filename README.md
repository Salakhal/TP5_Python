# TP5 : Exceptions en Python

## Objectif général
Apprendre à gérer les **erreurs et exceptions** en Python, à créer des **exceptions personnalisées**, et à sécuriser des opérations métier ou de fichiers CSV.

---

## Exercice 1 : Compte bancaire

### Objectif pédagogique
- Comprendre la gestion des erreurs métier.
- Créer des exceptions personnalisées pour des cas spécifiques (solde insuffisant, dépôt négatif…).

### Classes principales
- `SoldeInsuffisantException` : levée si le solde est insuffisant pour un retrait.
- `MontantNegatifException` *(optionnel pour extension)* : levée si dépôt négatif.
- `CompteBancaire` :
  - Attributs : `nom`, `solde`
  - Méthodes : `deposer(montant)`, `retirer(montant)`, `afficher()`

##  Exemple d’exécution (image)
 
Voici un exemple de l'exécution du programme (screenshot) :

<img width="713" height="114" alt="image" src="https://github.com/user-attachments/assets/c73bd655-acda-4e3e-b3a8-fc75c231896f" />


# Exercice 2 : Système de réservation

## Objectif pédagogique
- Créer un système robuste avec plusieurs types d’exceptions.
- Valider les entrées utilisateur et gérer la capacité maximale d’un événement.
- Appliquer des bonnes pratiques de journalisation et gestion d’erreurs.

---

## Classes principales

### Evenement
- **Attributs** :
  - `nom` : nom de l’événement
  - `capacite` : capacité maximale
  - `places_reservees` : nombre de places déjà réservées
- **Méthodes** :
  - `reserver(nom_client, nb_places)` : réserve des places pour un client
  - `afficher()` : affiche l’état des réservations

### Exceptions
- `ReservationException` : exception de base pour les erreurs de réservation
- `CapaciteDepasseeException` : levée si le nombre de places demandé dépasse la capacité
- `NombreInvalideException` : levée si le nombre de places demandé est <= 0
- `NomClientInvalideException` : levée si le nom du client est vide

---

##  Exemple d’exécution (image)
 
Voici un exemple de l'exécution du programme (screenshot) :

<img width="1090" height="318" alt="image" src="https://github.com/user-attachments/assets/b611eaa5-5541-4f61-8258-41c20c03bfaf" />


# Exercice 3 : Import CSV sécurisé

## Objectif pédagogique
- Renforcer la maîtrise des exceptions personnalisées appliquées à la lecture et validation de fichiers CSV.
- Séparer clairement le flux nominal des erreurs métier.
- Appliquer de bonnes pratiques de validation et journalisation.

---

## Scénario
- Le script doit lire un fichier CSV d’articles au format : `id;nom;prix`
- Vérifications :
  - Vérifier que le fichier existe
  - Contrôler que chaque ligne contient exactement 3 colonnes
  - Vérifier que le prix est numérique et positif
- Lever des exceptions spécifiques si :
  - Le fichier est introuvable
  - Une ligne est invalide (colonnes manquantes ou en trop)
  - Le prix est négatif ou non numérique

---


## Points clés à implémenter
- Fonction `charger_csv(chemin)` :
  - Renvoie une liste de dictionnaires : `{"id":…, "nom":…, "prix":…}`
  - Lève les exceptions appropriées en cas d’erreur
- Gestionnaire `try/except` dans `main.py` pour afficher des messages clairs
- Logger facultatif (`erreurs.log`) pour tracer les anomalies
- Ignorer les lignes vides
- Valider que le prix > 0 et convertible en float


##  Exemple d’exécution (image)
 
Voici un exemple de l'exécution du programme (screenshot) :

<img width="560" height="198" alt="image" src="https://github.com/user-attachments/assets/8e10460d-b941-45cc-8624-967c2c53dc8d" />







































