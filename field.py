# field.py
from randomizer import Randomizer
from location import Location
from animal import Animal
from typing import List, Optional
from fox import Fox # Mantenha se Fox e Rabbit forem usados para tipo, mas idealmente, Animal seria suficiente
from rabbit import Rabbit # Mantenha se Fox e Rabbit forem usados para tipo, mas idealmente, Animal seria suficiente
from actor import Actor # Importar Actor para o campo

class Field:
    """
    Representa uma grade retangular de posições de campo.
    Cada posição é capaz de armazenar um único animal/objeto.
    """

    def __init__(self, depth: int, width: int):
        """
        Representa um campo com as dimensões dadas.
        """
        self.depth = depth
        self.width = width
        self.field: dict[Location, Actor] = {}
        self._rand = Randomizer.get_random()

    def place_actor(self, actor: Actor, location: Location):
        """
        Coloca um ator na localização dada.
        Se já houver um ator na localização, ele será substituído.
        """
        assert location is not None
        self.field[location] = actor
        actor.set_location(location)

    def remove_actor(self, location: Location):
        """Remove um ator de uma localização."""
        if location in self.field:
            actor = self.field.pop(location)
            actor.set_dead()
            return actor
        return None

    def get_object_at(self, location: Location) -> Optional[Actor]:
        """Retorna o ator na localização dada, ou None se vazia."""
        return self.field.get(location)

    def clear(self):
        """Esvazia o campo."""
        self.field.clear()

    def get_actors(self) -> List[Actor]:
        """Retorna uma lista de todos os atores no campo."""
        return list(self.field.values())
    
    def __init__(self, depth: int, width: int):
        """
        Representa um campo com as dimensões dadas.
        """
        self.depth = depth
        self.width = width
        self.field: dict[Location, Animal] = {}
        self._rand = Randomizer.get_random()

    def remove_animal(self, location: Location):
        """Remove um animal de uma localização."""
        if location in self.field:
            animal = self.field.pop(location)
            animal.set_dead()
            return animal
        return None

    def get_object_at(self, location: Location) -> Optional[Animal]:
        """Retorna o animal na localização dada, ou None se vazia."""
        return self.field.get(location)

    def get_actor(self) -> List[Actor]:
        """Retorna uma lista de todos os animais no campo."""
        # Não é necessário iterar por todas as células se o `field` é um dicionário Location -> Animal
        # Basta retornar os valores do dicionário.
        return list(self.field.values())

    def get_adjacent_locations(self, location: Location) -> List[Location]:
        """
        Retorna uma lista de localizações adjacentes à localização dada.
        Considera localizações dentro dos limites do campo.
        """
        locations = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue

                new_row = location.row + dr
                new_col = location.col + dc

                if 0 <= new_row < self.depth and 0 <= new_col < self.width:
                    locations.append(Location(new_row, new_col))
        
        self._rand.shuffle(locations)
        return locations

    def get_free_adjacent_locations(self, location: Location) -> List[Location]:
        """
        Retorna uma lista de localizações adjacentes vazias.
        """
        free = []
        adjacent = self.get_adjacent_locations(location)
        for loc in adjacent:
            if self.get_object_at(loc) is None:
                free.append(loc)
        return free

    def get_depth(self) -> int:
        """Retorna a profundidade do campo."""
        return self.depth

    def get_width(self) -> int:
        """Retorna a largura do campo."""
        return self.width
    
