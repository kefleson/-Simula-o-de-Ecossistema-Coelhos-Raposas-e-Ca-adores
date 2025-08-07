# actor.py
from abc import ABC, abstractmethod
from location import Location
from randomizer import Randomizer

class Actor(ABC):
    """
    Classe base abstrata para todos os atores na simulação (Animais e Caçadores).
    Define a interface comum que todos os atores devem seguir.
    """
    def __init__(self, location: Location, random_age: bool, max_age: int):
        """
        Inicializa um novo ator.
        
        Args:
            location (Location): A localização inicial do ator.
            random_age (bool): Se o ator deve ter uma idade aleatória inicial.
            max_age (int): A idade máxima que o ator pode alcançar.
        """
        self._location = location
        self._alive = True
        self._age = 0
        self.MAX_AGE = max_age
        
        if random_age:
            rand = Randomizer.get_random()
            self._age = rand.randint(0, self.MAX_AGE - 1)

    def get_location(self) -> Location:
        """Retorna a localização atual do ator."""
        return self._location

    def set_location(self, new_location: Location):
        """Define a nova localização do ator."""
        self._location = new_location

    def is_alive(self) -> bool:
        """Retorna se o ator está vivo."""
        return self._alive

    def set_dead(self):
        """Define o ator como morto."""
        self._alive = False
        self._location = None

    @abstractmethod
    def run(self, current_field, next_field_state):
        """
        Define o comportamento do ator em um passo da simulação.
        Deve ser implementado por cada subclasse.
        """
        pass

    def _increment_age(self):
        """
        Incrementa a idade do ator. Isto pode resultar na morte por velhice.
        """
        self._age += 1
        if self._age > self.MAX_AGE:
            self.set_dead()