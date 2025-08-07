# simulator.py
import time
from typing import List, Type
from field import Field
from simulator_view import SimulatorView
from randomizer import Randomizer
from rabbit import Rabbit
from fox import Fox
from animal import Animal
from location import Location
from hunter import Hunter  # Importar a classe Hunter para o simulador
import json
from actor import Actor  # Importar a classe Actor para o simulador

class Simulator:
    """
    Um simulador simples predador-presa, baseado em um campo retangular
    contendo coelhos e raposas.
    """

    FOX_CREATION_PROBABILITY = 0.02
    RABBIT_CREATION_PROBABILITY = 0.08
    HUNTER_CREATION_PROBABILITY = 0.01  # Probabilidade de criação de caçadores

    def set_params(self, create_probability_params: dict):
        """
        Define os parâmetros dos animais e do simulador.
        Se não forem fornecidos, usa os valores padrão.
        """
        # Agora as chaves do dicionário correspondem às constantes da classe
        self.FOX_CREATION_PROBABILITY = create_probability_params.get('FOX_CREATION_PROBABILITY', self.FOX_CREATION_PROBABILITY)
        self.RABBIT_CREATION_PROBABILITY = create_probability_params.get('RABBIT_CREATION_PROBABILITY', self.RABBIT_CREATION_PROBABILITY)
        self.HUNTER_CREATION_PROBABILITY = create_probability_params.get('HUNTER_CREATION_PROBABILITY', self.HUNTER_CREATION_PROBABILITY)

    def __init__(self, field, view, seed=None, create_probability_params=None):
        """
        Cria um simulador com o campo e a visualização fornecidos.
        Opcionalmente, uma semente pode ser fornecida para o Randomizer.
        """
        # Se uma semente for fornecida, inicializa o gerador aleatório.
        if seed is not None:
            Randomizer.get_random().seed(seed)

        self.field = field
        self.view = view
        self.step = 0
        self._rand = Randomizer.get_random()
        self.reset()
        self.initial_field_state = self._get_field_snapshot()
        
        if create_probability_params:
                self.set_params(create_probability_params)

        self.reset()
        self.initial_field_state = self._get_field_snapshot()
    # O restante da classe Simulator permanece o mesmo

    def _get_field_snapshot(self):
        """
        Retorna uma representação do estado atual do campo para salvamento.
        """
        snapshot = []
        for Actor in self.field.get_actor():
            if Actor.is_alive():
                location = Actor.get_location()
                snapshot.append({
                    'type': Actor.__class__.__name__,
                    'row': location.row,
                    'col': location.col
                })
        return snapshot

    def get_field(self) -> Field:
        """
        Retorna o campo atual.
        """
        return self.field

    def _populate(self, field: Field):
        """
        Popula o campo com uma quantidade inicial de raposas e coelhos.
        """
        field.clear()


        for row in range(field.get_depth()):
            for col in range(field.get_width()):
                location = Location(row, col)
            
                if self._rand.random() <= self.RABBIT_CREATION_PROBABILITY:
                    rabbit = Rabbit(True, location)
                    field.place_actor(rabbit, location)
            
                if self._rand.random() <= self.FOX_CREATION_PROBABILITY:
                    fox = Fox(True, location)
                    field.place_actor(fox, location)
                
                if self._rand.random() <= self.HUNTER_CREATION_PROBABILITY:
                    hunter = Hunter(location, True)
                    field.place_actor(hunter, location)
                
    def reset(self):
        """
        Redefine a simulação para um estado inicial conhecido.
        """
        self.step = 0
        self.field.clear()
        self._populate(self.field)
        self.view.stats.reset() # Redefine as estatísticas da view

    def simulate_one_step(self):
        """
        Executa um único passo da simulação.
        """
        self.step += 1
        
        next_field_state = Field(self.field.get_depth(), self.field.get_width())

        actor_to_process = list(self.field.get_actor())
        
        self._rand.shuffle(actor_to_process)

        for animal in actor_to_process:
            if animal.is_alive():
                animal.run(self.field, next_field_state)

        self.field.clear()
        for Actor in next_field_state.get_actor():
            if Actor.is_alive():
                self.field.place_actor(Actor, Actor.get_location())


    def simulate(self, num_steps: int):
        """
        Executa a simulação por um determinado número de passos.
        """
        for _ in range(num_steps):
            if not self.view.is_viable(self.field):
                break
            self.simulate_one_step()
            time.sleep(0.01)

        if not self.view.is_viable(self.field):
            print("Simulação encerrada porque a população não é mais viável.")
        else:
            print("Simulação concluída.")

        self.view.show_final_plot()


    def run_long_simulation(self):
        """
        Executa a simulação a partir de seu estado atual por um
        período razoavelmente longo (4000 passos) ou até não ser mais viável.
        """
        print("Iniciando simulação longa (até 4000 passos)...")
        self.simulate(4000)

    def save_initial_field(self, file_path):
        """
        Salva o estado do campo inicial em um arquivo JSON.
        """
        try:
            save_data = {
                "parameters": {
                    "create_probabilities": {
                        "RABBIT_CREATION_PROBABILITY": self.RABBIT_CREATION_PROBABILITY,
                        "FOX_CREATION_PROBABILITY": self.FOX_CREATION_PROBABILITY,
                        "HUNTER_CREATION_PROBABILITY": self.HUNTER_CREATION_PROBABILITY
                    },
                    "rabbit_params": {
                        "MAX_AGE": Rabbit.MAX_AGE,
                        "BREEDING_AGE": Rabbit.BREEDING_AGE,
                        "BREEDING_PROBABILITY": Rabbit.BREEDING_PROBABILITY,
                        "MAX_LITTER_SIZE": Rabbit.MAX_LITTER_SIZE
                    },
                    "fox_params": {
                        "MAX_AGE": Fox.MAX_AGE,
                        "BREEDING_AGE": Fox.BREEDING_AGE,
                        "BREEDING_PROBABILITY": Fox.BREEDING_PROBABILITY,
                        "MAX_LITTER_SIZE": Fox.MAX_LITTER_SIZE
                    },
                    "hunter_params": {
                        "MAX_AGE": Hunter.MAX_AGE,
                        "BREEDING_AGE": Hunter.BREEDING_AGE,
                        "BREEDING_PROBABILITY": Hunter.BREEDING_PROBABILITY,
                        "MAX_LITTER_SIZE": Hunter.MAX_LITTER_SIZE
                    }
                },
                "field": self._get_field_snapshot()
            }
            with open(file_path, 'w') as f:
                json.dump(save_data, f, indent=4)
            return True
        except Exception as e:
            print(f"Erro ao salvar o campo: {e}")
            return False
   

    def load_field_from_file(self, file_path):
        """
        Carrega o estado do campo e os parâmetros da simulação a partir de um arquivo JSON.
        """
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)

            # 🔁 Aplicar os parâmetros da simulação (se existirem)
            params = data.get("parameters", {})
            create_probs = params.get("create_probabilities", {})
            rabbit_params = params.get("rabbit_params", {})
            fox_params = params.get("fox_params", {})
            hunter_params = params.get("hunter_params", {})

            # Atualiza parâmetros das classes
            if create_probs:
                self.set_params(create_probs)

            if rabbit_params:
                Rabbit.set_params(**rabbit_params)
            if fox_params:
                Fox.set_params(**fox_params)
            if hunter_params:
                Hunter.set_params(**hunter_params)

            # 🔁 Aplicar o estado do campo
            snapshot = data.get("field", [])
            self.field.clear()

            for animal_data in snapshot:
                animal_type = animal_data['type']
                row = animal_data['row']
                col = animal_data['col']
                location = Location(row, col)

                if animal_type == 'Rabbit':
                    animal = Rabbit(True, location)
                elif animal_type == 'Fox':
                    animal = Fox(True, location)
                elif animal_type == 'Hunter':
                    animal = Hunter(location, True)
                else:
                    continue

                self.field.place_actor(animal, location)

            self.step = 0
            self.view.stats.reset()
            return True

        except FileNotFoundError:
            print(f"Arquivo não encontrado: {file_path}")
            return False
        except Exception as e:
            print(f"Erro ao carregar o campo: {e}")
            return False