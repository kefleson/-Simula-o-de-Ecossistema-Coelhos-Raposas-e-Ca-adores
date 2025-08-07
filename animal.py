# animal.py
from abc import ABC, abstractmethod
from location import Location

class Animal(ABC):
    """
    Classe base abstrata para todos os animais na simulação.
    Define a interface comum que todos os animais devem seguir.
    """
    def __init__(self, location: Location, random_age: bool = False):
        self._location = location
        self._alive = True
        self._age = 0
        # A idade aleatória e outras inicializações específicas serão tratadas nas subclasses

    def get_location(self) -> Location:
        """Retorna a localização atual do animal."""
        return self._location

    def set_location(self, new_location: Location):
        """Define a nova localização do animal."""
        self._location = new_location

    def is_alive(self) -> bool:
        """Retorna se o animal está vivo."""
        return self._alive

    def set_dead(self):
        """Define o animal como morto."""
        self._alive = False
        self._location = None # Animal morto não tem localização

    @abstractmethod
    def run(self, current_field, next_field_state):
        """
        Define o comportamento do animal em um passo da simulação.
        Deve ser implementado por cada subclasse.
        """
        pass

    @abstractmethod
    def _increment_age(self):
        """
        Incrementa a idade do animal.
        Deve ser implementado por cada subclasse.
        """
        pass

    @abstractmethod
    def _can_breed(self) -> bool:
        """
        Verifica se o animal pode procriar.
        Deve ser implementado por cada subclasse.
        """
        pass

    @abstractmethod
    def _breed(self) -> int:
        """
        Calcula o número de nascimentos.
        Deve ser implementado por cada subclasse.
        """
        pass

    @abstractmethod
    def _give_birth(self, next_field_state, free_locations):
        """
        Realiza o nascimento de novos animais.
        Deve ser implementado por cada subclasse.
        """
        pass