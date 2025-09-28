from abc import ABC, abstractmethod

class ProjectBlueprint(ABC):                                   # Abstract Class
    @abstractmethod                                            # Decorator
    def registration(self): pass
        
    @abstractmethod
    def login(self): pass
        
    @abstractmethod
    def forget_password(self): pass
        
    # @abstractmethod
    def predict_price(self):pass