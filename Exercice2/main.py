from evenement import Evenement
from exceptions.reservation_exception import ReservationException

if __name__ == "__main__":
    concert = Evenement("Concert Marocain", 5)

   
    concert.reserver("", 2)         
    concert.reserver("Salma", 3)    
    concert.reserver("Ali", 2)       
    concert.reserver("Youssef", 2)   

    concert.afficher()
