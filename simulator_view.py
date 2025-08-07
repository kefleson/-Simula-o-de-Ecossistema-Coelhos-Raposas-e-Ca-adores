# simulator_view.py
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from field_stats import FieldStats
from animal import Animal
from fox import Fox
from rabbit import Rabbit
from location import Location # Importar a classe Location
from actor import Actor # Importar a classe Actor
from hunter import Hunter  # Importar a classe Hunter para visualização

class SimulatorView:
    """
    Representa uma visualização da grade da simulação.
    """
    def __init__(self, depth, width):
        """
        Inicializa a visualização com as dimensões da grade.
        """
        self.stats = FieldStats()
        self.cm = ListedColormap(['white', 'red', 'green', 'blue'])  # Cores para fundo, raposa, coelho e caçador
        self.depth = depth
        self.width = width
    
    def show_status(self, step, field, ax):
        """
        Desenha o estado da grade no eixo 'ax'.
        """
        self.stats.reset() 
        self.stats._generate_counts(field)
        
        grid_data = [[0] * self.width for _ in range(self.depth)]
        for y in range(self.depth):
            for x in range(self.width):
                # Correção aqui: cria um objeto Location para passar para o método
                location = Location(y, x)
                animal = field.get_object_at(location)
                if animal is not None:
                    if isinstance(animal, Fox):
                        grid_data[y][x] = 1 # 1 para raposa (vermelho)
                    if isinstance(animal, Rabbit):
                        grid_data[y][x] = 2 # 2 para coelho (verde)
                    elif isinstance(animal, Hunter):
                        grid_data[y][x] = 3 # 3 para caçador (azul)
        
        ax.imshow(grid_data, cmap=self.cm, interpolation='nearest')
        ax.set_title(f"Passo: {step}\nPopulação: {self.stats.get_population_details(field)}")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlim(-0.5, self.width - 0.5)
        ax.set_ylim(-0.5, self.depth - 0.5)
        ax.set_aspect('equal', adjustable='box')

    def is_viable(self, field):
        """
        Verifica se a simulação ainda é viável.
        """
        return self.stats.is_viable(field)

    def show_final_plot(self):
        """
        Mostra o gráfico final de estatísticas.
        (A ser implementado, se necessário)
        """
        pass