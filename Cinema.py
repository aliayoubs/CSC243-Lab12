class Hall:
    def __init__(self,name,seats):
        self.name = name
        self.__seats = seats
    
    def get_seats(self):
        return self.__seats
    
    def _has_seats(self):
        return self.__seats > 0

    def has_seats(self):
        return self._has_seats()

    def set_seats(self, n):
        if 0 <= n <= 100:
            self.__seats = n 
        else:
            print("Invalid seats.")
    
    def __str__(self):
        return f'Hall {self.name}: {self.__seats} seats '
        
        
