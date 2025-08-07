# rabbit.py
from randomizer import Randomizer
from location import Location
from animal import Animal
from abc import ABC

class Rabbit(Animal, ABC):
    """
    Representa um coelho que vive em um campo.
    """
    # Características da classe
    MAX_AGE = 50
    BREEDING_AGE = 2
    BREEDING_PROBABILITY = 0.12
    MAX_LITTER_SIZE = 4
    
    # Adicionando a classe para se referir a ela mesma
    animal_class = 'rabbit'
    

    @classmethod
    def set_params(cls, **kwargs):
        """
        Define os parâmetros da classe Rabbit usando um dicionário de argumentos de palavras-chave.
        """
        cls.MAX_AGE = kwargs.get('MAX_AGE', cls.MAX_AGE)
        cls.BREEDING_AGE = kwargs.get('BREEDING_AGE', cls.BREEDING_AGE)
        cls.BREEDING_PROBABILITY = kwargs.get('BREEDING_PROBABILITY', cls.BREEDING_PROBABILITY)
        cls.MAX_LITTER_SIZE = kwargs.get('MAX_LITTER_SIZE', cls.MAX_LITTER_SIZE)

    def __init__(self, random_age: bool, location: Location):
        super().__init__(location, random_age) # Chama o construtor da classe base

        if random_age:
            rand = Randomizer.get_random()
            self._age = rand.randint(0, self.MAX_AGE - 1)

    def run(self, current_field, next_field_state):
        """
        Simula o comportamento de um coelho, replicando a lógica da versão 1.
        Primeiro envelhece, depois procria e se move se estiver vivo.
        """
        self._increment_age()

        if self.is_alive():
            # Obtém uma lista de localizações adjacentes livres para procriação e movimento.
            free_locations = next_field_state.get_free_adjacent_locations(self.get_location())

            # Tenta procriar em uma localização livre, se houver.
            if free_locations:
                self._give_birth(next_field_state, free_locations)

            # Se houver localizações livres, tenta se mover.
            if free_locations:
                new_location = free_locations.pop(0)
                self.set_location(new_location)
                next_field_state.place_actor(self, new_location)
            else:
                # Morre por superpopulação se não houver locais para se mover.
                self.set_dead()

    def _increment_age(self):
        """
        Aumenta a idade. Isto pode resultar na morte do coelho.
        """
        self._age += 1
        if self._age > self.MAX_AGE:
            self.set_dead()

    def _give_birth(self, next_field_state, free_locations):
        """
        Realiza o nascimento de novos coelhos em localizações adjacentes livres.
        """
        births = self._breed()
        if births > 0:
            for _ in range(births): # Use _ se a variável não for usada
                if not free_locations:
                    break
                loc = free_locations.pop(0)
                young = Rabbit(False, loc) # Novo coelho não tem idade aleatória
                next_field_state.place_actor(young, loc)

    def _breed(self) -> int:
        """
        Gera um número representando o número de nascimentos,
        se pode procriar.
        """
        rand = Randomizer.get_random()
        if self._can_breed() and rand.random() <= self.BREEDING_PROBABILITY:
            return rand.randint(1, self.MAX_LITTER_SIZE)
        else:
            return 0

    def _can_breed(self) -> bool:
        """Um coelho pode procriar se está vivo e atingiu a idade de procriação."""
        return self._age >= self.BREEDING_AGE
    
'''    def set_params(self, max_age: int, breeding_age: int, breeding_prob: float, max_litter_size: int):
        """
        Define os parâmetros do coelho.
        """
        self.MAX_AGE = max_age
        self.BREEDING_AGE = breeding_age
        self.BREEDING_PROBABILITY = breeding_prob
        self.MAX_LITTER_SIZE = max_litter_size'''