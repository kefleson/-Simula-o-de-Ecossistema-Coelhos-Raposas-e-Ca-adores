# fox.py
from randomizer import Randomizer
from rabbit import Rabbit
from location import Location
from animal import Animal

class Fox(Animal):
    """
    Um modelo simples de uma raposa.
    Raposas envelhecem, se movem, comem coelhos e morrem.
    """

    BREEDING_AGE = 15
    MAX_AGE = 150
    BREEDING_PROBABILITY = 0.08
    MAX_LITTER_SIZE = 2
    RABBIT_FOOD_VALUE = 9
    MAX_FOOD_LEVEL = 10

    animal_class = 'fox'

    @classmethod
    def set_params (cls, **kwargs):
        """
        Define os parâmetros da classe Fox usando um dicionário de argumentos de palavras-chave.
        """
        cls.MAX_AGE = kwargs.get('MAX_AGE', cls.MAX_AGE)
        cls.BREEDING_AGE = kwargs.get('BREEDING_AGE', cls.BREEDING_AGE)
        cls.BREEDING_PROBABILITY = kwargs.get('BREEDING_PROBABILITY', cls.BREEDING_PROBABILITY)
        cls.MAX_LITTER_SIZE = kwargs.get('MAX_LITTER_SIZE', cls.MAX_LITTER_SIZE)
    

    def __init__(self, random_age: bool, location: Location):
        super().__init__(location, random_age)

        rand = Randomizer.get_random() # Instancia o randomizador aqui
        if random_age:
            self._age = rand.randint(0, self.MAX_AGE - 1)
        # Inicializa o food_level independentemente da idade aleatória
        self.food_level = rand.randint(0, self.RABBIT_FOOD_VALUE - 1)

    def run(self, current_field, next_field_state):
        """
        Define o comportamento da raposa em um passo da simulação.
        """
        self._increment_age()
        self._increment_hunger()

        if self.is_alive():
            # Primeiro, tenta encontrar comida (coelhos).
            self._give_birth(next_field_state, current_field.get_free_adjacent_locations(self._location))

            if self.is_alive():
                
                food_location = self._find_food(current_field)
                if food_location:
                    self.set_location(food_location)
                    next_field_state.place_actor(self, food_location)
                else:
                    free_locations = current_field.get_free_adjacent_locations(self._location)
                    if free_locations:
                        new_loc = free_locations[0]
                        next_field_state.place_actor(self, new_loc)
                    else:
                        next_field_state.place_actor(self, self._location)

    def _increment_age(self):
        """
        Aumenta a idade. Isto pode resultar na morte da raposa.
        """
        self._age += 1
        if self._age > self.MAX_AGE:
            self.set_dead()

    def _increment_hunger(self):
        """
        Aumenta o nível de fome. Isto pode resultar na morte da raposa por fome.
        """
        self.food_level -= 1
        if self.food_level <= 0:
            self.set_dead()

    def _find_food(self, field):
        """
        Procura por coelhos adjacentes à localização atual.
        Apenas o primeiro coelho vivo é comido.
        """
        adjacent = field.get_adjacent_locations(self._location)

        for loc in adjacent:
            animal = field.get_object_at(loc)
            if isinstance(animal, Rabbit) and animal.is_alive():
                field.remove_animal(loc) # Remove o coelho do campo atual (já o define como morto)
                self.food_level = self.RABBIT_FOOD_VALUE
                return loc

        return None

    def _give_birth(self, next_field_state, free_locations):
        """
        Realiza o nascimento de novas raposas em localizações adjacentes livres.
        """
        births = self._breed()
        if births > 0:
            for _ in range(births):
                if not free_locations:
                    break
                loc = free_locations.pop(0)
                young = Fox(False, loc)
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
        """Uma raposa pode procriar se está viva, atingiu a idade de procriação e não está com muita fome."""
        return self._age >= self.BREEDING_AGE 
    
