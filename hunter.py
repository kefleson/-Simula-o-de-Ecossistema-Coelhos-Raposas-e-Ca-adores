# hunter.py
from actor import Actor
from location import Location
from randomizer import Randomizer
from fox import Fox
from rabbit import Rabbit
from typing import List

class Hunter(Actor):
    """
    Um caçador que caça raposas e coelhos.
    Caçadores envelhecem, se movem, caçam e morrem.
    """

    # Parâmetros padrão do caçador
    MAX_AGE = 200
    RABBIT_FOOD_VALUE = 40
    FOX_FOOD_VALUE = 50
    MAX_FOOD_LEVEL = 10
    BREEDING_AGE = 30
    BREEDING_PROBABILITY = 0.05
    MAX_LITTER_SIZE = 1
    HUNTER_CREATION_PROBABILITY = 0.01

    animal_class = 'hunter'

    @classmethod
    def set_params(cls, **kwargs):
        """
        Define os parâmetros da classe Hunter usando um dicionário de argumentos de palavras-chave.
        """
        cls.MAX_AGE = kwargs.get('MAX_AGE', cls.MAX_AGE)
        cls.BREEDING_AGE = kwargs.get('BREEDING_AGE', cls.BREEDING_AGE)
        cls.BREEDING_PROBABILITY = kwargs.get('BREEDING_PROBABILITY', cls.BREEDING_PROBABILITY)
        cls.MAX_LITTER_SIZE = kwargs.get('MAX_LITTER_SIZE', cls.MAX_LITTER_SIZE)


    def __init__(self, location: Location, random_age: bool = False):
        super().__init__(location, random_age, self.MAX_AGE)
        rand = Randomizer.get_random()
        self.food_level = rand.randint(0, self.MAX_FOOD_LEVEL)

    def run(self, current_field, next_field_state):
        """
        Define o comportamento do caçador em um passo da simulação,
        seguindo a lógica de procriação antes da caça.
        """
        self._increment_age()
        self._increment_hunger()

        if self.is_alive():
            # 1. Tenta procriar primeiro.
            # Obtém locais livres para a procriação, que serão usados também para o movimento.
            free_locations = current_field.get_free_adjacent_locations(self._location)
            self._give_birth(next_field_state, free_locations)

            if self.is_alive():
                # 2. Tenta caçar.
                prey_location = self._find_prey(current_field)
                if prey_location:
                    # Se encontrou presa, se move para lá e repõe a fome.
                    self.food_level = min(self.MAX_FOOD_LEVEL, self.food_level + self._get_prey_food_value(current_field, prey_location))
                    next_field_state.place_actor(self, prey_location)
                else:
                    # 3. Se não caçou, se move para um local livre se houver.
                    if free_locations:
                        new_loc = free_locations.pop(0)
                        next_field_state.place_actor(self, new_loc)
                    else:
                        # 4. Morte por superpopulação: se não há para onde ir, ele não é adicionado
                        # ao próximo campo e, portanto, morre.
                        pass


    def _increment_hunger(self):
        self.food_level -= 1
        if self.food_level <= 0:
            self.set_dead()

    def _find_prey(self, field):
        """
        Procura por presas (coelhos ou raposas) em locais adjacentes.
        Apenas retorna a localização da presa sem alterar o estado do caçador.
        """
        adjacent = field.get_adjacent_locations(self._location)
        for loc in adjacent:
            prey = field.get_object_at(loc)
            if (isinstance(prey, Rabbit) or isinstance(prey, Fox)) and prey.is_alive():
                return loc
        return None
    
    def _get_prey_food_value(self, field, location):
        """
        Retorna o valor nutricional da presa na localização dada.
        """
        prey = field.get_object_at(location)
        if isinstance(prey, Rabbit):
            return self.RABBIT_FOOD_VALUE
        elif isinstance(prey, Fox):
            return self.FOX_FOOD_VALUE
        return 0

    def _increment_age(self):
        self._age += 1
        if self._age > self.MAX_AGE:
            self.set_dead()

    def _give_birth(self, next_field_state, free_locations):
        births = self._breed()
        if births > 0:
            for _ in range(births):
                if not free_locations:
                    break
                loc = free_locations.pop(0)
                young = Hunter(loc, False)
                # 📢 CORREÇÃO: Adicionando o filhote ao próximo estado do campo
                next_field_state.place_actor(young, loc)
    
    def _breed(self) -> int:
        rand = Randomizer.get_random()
        if self._can_breed() and rand.random() <= self.BREEDING_PROBABILITY:
            return rand.randint(1, self.MAX_LITTER_SIZE)
        else:
            return 0
    
    def _can_breed(self) -> bool:
        return self._age >= self.BREEDING_AGE 
    