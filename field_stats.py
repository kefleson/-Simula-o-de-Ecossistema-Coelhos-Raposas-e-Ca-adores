# field_stats.py
from counter import Counter
from location import Location
from animal import Animal
from typing import List, Optional
from rabbit import Rabbit # Manter importação para a regra de viabilidade atual
from fox import Fox     # Manter importação para a regra de viabilidade atual
from hunter import Hunter  # Importar a classe Hunter para estatísticas
from actor import Actor  # Importar a classe Actor para estatísticas

class FieldStats:
    """
    Esta classe coleta e fornece alguns dados estatísticos sobre o estado
    de um campo. É flexível: criará e manterá um contador para qualquer
    classe de objeto encontrada no campo.
    """

    def __init__(self):
        """Constrói um objeto FieldStats."""
        # Contadores para cada tipo de entidade (raposa, coelho, etc.) na simulação
        self.counters: dict[type, Counter] = {}
        # Se os contadores estão atualmente atualizados
        self.counts_valid = False

    def get_population_details(self, field) -> str:
        """
        Obtém detalhes do que está no campo.
        :return: Uma string descrevendo o que está no campo
        """
        if not self.counts_valid:
            self._generate_counts(field)

        details = []
        # Acessa os itens de forma segura, garantindo que o contador existe
        for class_type, counter_obj in self.counters.items():
            details.append(f"{counter_obj.get_name()}: {counter_obj.get_count()}")

        return " ".join(details)

    def reset(self):
        """
        Invalida o conjunto atual de estatísticas; redefine todos
        os contadores para zero.
        """
        self.counts_valid = False
        for counter in self.counters.values():
            counter.reset()

    def increment_count(self, animal_class: type):
        """
        Incrementa o contador para uma classe de animal.
        :param animal_class: A classe do animal a incrementar
        """
        if animal_class not in self.counters:
            self.counters[animal_class] = Counter(animal_class.__name__)
        self.counters[animal_class].increment()

    def count_finished(self):
        """Indica que uma contagem de animais foi completada."""
        self.counts_valid = True

    def is_viable(self, field) -> bool:
        """
        Determina se a simulação ainda é viável.
        Ou seja, se deve continuar a executar.
        Retorna True se há pelo menos um coelho E uma raposa no campo.
        """
        if not self.counts_valid:
            self._generate_counts(field)

        # Acessa os contadores diretamente, usando .get para segurança
        has_rabbits = self.counters.get(Rabbit, Counter('Rabbit')).get_count() > 0
        has_foxes = self.counters.get(Fox, Counter('Fox')).get_count() > 0
        has_hunters = self.counters.get(Hunter, Counter('Hunter')).get_count() > 0

        return has_rabbits and has_foxes and has_hunters

    def _generate_counts(self, field):
        """
        Gera as contagens de todos os animais no campo.
        """
        self.reset()
        for Actor in field.get_actor():
            if Actor.is_alive():
                self.increment_count(Actor.__class__)
        self.count_finished()