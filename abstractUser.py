from abc import abc, abstractmethod

class AbstractUser(abc):
    @property
    def __init__(self, id, username, email, role):
        self.id = id
        self.username = username
        self.email = email
        self.role = role

    @abstractmethod
    def get_full_name(self):
        return # don't know what to return here 
    
class ClubAdmin(AbstractUser):
    def __init__(self, id, username, email, role, position):
        super().__init__(id, username, email, role)
        self.position = position

class SystemAdmin(AbstractUser):
    pass

class Student(AbstractUser):
    def __init__(self, id, username, email, role, major, year):
        super().__init__(id, username, email, role)
        self.major = major
        self.year = year