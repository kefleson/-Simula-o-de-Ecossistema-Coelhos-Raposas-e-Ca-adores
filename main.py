# main.py
import tkinter as tk
from tkinter import messagebox
from SimulationGUI import SimulationGUI
from random import randint
import os
import json
import randomizer
from field import Field 
from simulator import Simulator
from simulator_view import SimulatorView
from rabbit import Rabbit
from fox import Fox
from hunter import Hunter

class AppController:
    def __init__(self, master):
        self.master = master
        self.master.title("Simulação de Ecossistema")
        self.current_frame = None
        self.initial_seed = randint(0, 10000)
        self.setup_start_screen()

    def setup_start_screen(self):
        if self.current_frame:
            self.current_frame.destroy()

        self.start_frame = tk.Frame(self.master, padx=20, pady=20)
        self.current_frame = self.start_frame
        self.start_frame.pack(fill=tk.BOTH, expand=True)

        title_label = tk.Label(self.start_frame, text="SSimulação de Ecossistema", font=("Arial", 24, "bold"))
        title_label.pack(pady=20)

        # ADICIONADO: Frame para a entrada da semente
        seed_frame = tk.LabelFrame(self.start_frame, text="Semente da Simulação", padx=10, pady=10)
        seed_frame.pack(pady=10)

        tk.Label(seed_frame, text="Semente:").pack(side=tk.LEFT, padx=5)
        self.seed_entry = tk.Entry(seed_frame)
        self.seed_entry.insert(0, str(self.initial_seed)) # Semente aleatória como valor padrão
        self.seed_entry.pack(side=tk.LEFT, padx=5)

        # Frame de Controles
        controls_frame = tk.LabelFrame(self.start_frame, text="Parâmetros da Simulação", padx=10, pady=10)
        controls_frame.pack(pady=10)

        rabbit_frame = tk.LabelFrame(controls_frame, text="Coelho", padx=10, pady=10)
        rabbit_frame.pack(side=tk.LEFT, padx=10)

        tk.Label(rabbit_frame, text="Idade Máxima:").pack(anchor=tk.W)
        self.rabbit_max_age_entry = tk.Entry(rabbit_frame)
        self.rabbit_max_age_entry.insert(0, str(Rabbit.MAX_AGE))
        self.rabbit_max_age_entry.pack()

        tk.Label(rabbit_frame, text="Idade de Procriação:").pack(anchor=tk.W)
        self.rabbit_breeding_age_entry = tk.Entry(rabbit_frame)
        self.rabbit_breeding_age_entry.insert(0, str(Rabbit.BREEDING_AGE))
        self.rabbit_breeding_age_entry.pack()

        tk.Label(rabbit_frame, text="Probabilidade de Procriação:").pack(anchor=tk.W)
        self.rabbit_breeding_prob_entry = tk.Entry(rabbit_frame)
        self.rabbit_breeding_prob_entry.insert(0, str(Rabbit.BREEDING_PROBABILITY))
        self.rabbit_breeding_prob_entry.pack()

        tk.Label(rabbit_frame, text="Número de Filhotes:").pack(anchor=tk.W)
        self.rabbit_max_litter_entry = tk.Entry(rabbit_frame)
        self.rabbit_max_litter_entry.insert(0, str(Rabbit.MAX_LITTER_SIZE))
        self.rabbit_max_litter_entry.pack()

        tk.Label(rabbit_frame, text="Probabilidade de Criação:").pack(anchor=tk.W)  
        self.rabbit_creation_prob_entry = tk.Entry(rabbit_frame)
        self.rabbit_creation_prob_entry.insert(0, str(Simulator.RABBIT_CREATION_PROBABILITY))
        self.rabbit_creation_prob_entry.pack()

        

        fox_frame = tk.LabelFrame(controls_frame, text="Raposa", padx=10, pady=10)
        fox_frame.pack(side=tk.RIGHT, padx=10)

        tk.Label(fox_frame, text="Idade Máxima:").pack(anchor=tk.W)
        self.fox_max_age_entry = tk.Entry(fox_frame)
        self.fox_max_age_entry.insert(0, str(Fox.MAX_AGE))
        self.fox_max_age_entry.pack()

        tk.Label(fox_frame, text="Idade de Procriação:").pack(anchor=tk.W)
        self.fox_breeding_age_entry = tk.Entry(fox_frame)
        self.fox_breeding_age_entry.insert(0, str(Fox.BREEDING_AGE))
        self.fox_breeding_age_entry.pack()

        tk.Label(fox_frame, text="Probabilidade de Procriação:").pack(anchor=tk.W)
        self.fox_breeding_prob_entry = tk.Entry(fox_frame)
        self.fox_breeding_prob_entry.insert(0, str(Fox.BREEDING_PROBABILITY))
        self.fox_breeding_prob_entry.pack()

        tk.Label(fox_frame, text="Número de Filhotes:").pack(anchor=tk.W)
        self.fox_max_litter_entry = tk.Entry(fox_frame)
        self.fox_max_litter_entry.insert(0, str(Fox.MAX_LITTER_SIZE))
        self.fox_max_litter_entry.pack()    

        tk.Label(fox_frame, text="Probabilidade de Criação:").pack(anchor=tk.W)
        self.fox_creation_prob_entry = tk.Entry(fox_frame)
        self.fox_creation_prob_entry.insert(0, str(Simulator.FOX_CREATION_PROBABILITY))
        self.fox_creation_prob_entry.pack()
        
        fox_frame = tk.LabelFrame(controls_frame, text="Caçador", padx=10, pady=10)
        fox_frame.pack(side=tk.RIGHT, padx=10)
         
        tk.Label(fox_frame, text="Idade Máxima do Caçador:").pack(anchor=tk.W)
        self.hunter_max_age_entry = tk.Entry(fox_frame) 
        self.hunter_max_age_entry.insert(0, str(Hunter.MAX_AGE))
        self.hunter_max_age_entry.pack()

        tk.Label(fox_frame, text="Idade de Procriação do Caçador:").pack(anchor=tk.W)
        self.hunter_breeding_age_entry = tk.Entry(fox_frame)   
        self.hunter_breeding_age_entry.insert(0, str(Hunter.BREEDING_AGE))
        self.hunter_breeding_age_entry.pack()

        tk.Label(fox_frame, text="Probabilidade de Procriação do Caçador:").pack(anchor=tk.W)
        self.hunter_breeding_prob_entry = tk.Entry(fox_frame)
        self.hunter_breeding_prob_entry.insert(0, str(Hunter.BREEDING_PROBABILITY))
        self.hunter_breeding_prob_entry.pack()

        tk.Label(fox_frame, text="Número de Filho do Caçador:").pack(anchor=tk.W)
        self.hunter_max_litter_entry = tk.Entry(fox_frame)
        self.hunter_max_litter_entry.insert(0, str(Hunter.MAX_LITTER_SIZE))
        self.hunter_max_litter_entry.pack()

        tk.Label(fox_frame, text="Probabilidade de Criação do Caçador:").pack(anchor=tk.W)
        self.hunter_creation_prob_entry = tk.Entry(fox_frame)   
        self.hunter_creation_prob_entry.insert(0, str(Simulator.HUNTER_CREATION_PROBABILITY))
        self.hunter_creation_prob_entry.pack()

        # O botão "Criar Nova Grade" agora usa a semente do campo de entrada
        btn_create = tk.Button(self.start_frame, text="Criar Nova Grade", command=self.on_create_new_grid)
        btn_create.pack(pady=10)

        # criar botao 

    def on_create_new_grid(self):
        try:
            seed_value = int(self.seed_entry.get())
            
            rabbit_params = {
                'MAX_AGE': int(self.rabbit_max_age_entry.get()),
                'BREEDING_AGE': int(self.rabbit_breeding_age_entry.get()),
                'BREEDING_PROBABILITY': float(self.rabbit_breeding_prob_entry.get()),
                'MAX_LITTER_SIZE': int(self.rabbit_max_litter_entry.get()),
            }

            fox_params = {
                'MAX_AGE': int(self.fox_max_age_entry.get()),
                'BREEDING_AGE': int(self.fox_breeding_age_entry.get()),
                'BREEDING_PROBABILITY': float(self.fox_breeding_prob_entry.get()),
                'MAX_LITTER_SIZE': int(self.fox_max_litter_entry.get()),
            }

            hunter_params = {
                'MAX_AGE': int(self.hunter_max_age_entry.get()),
                'BREEDING_AGE': int(self.hunter_breeding_age_entry.get()),
                'BREEDING_PROBABILITY': float(self.hunter_breeding_prob_entry.get()),
                'MAX_LITTER_SIZE': int(self.hunter_max_litter_entry.get()),
            }

            create_probability_params = {
                'RABBIT_CREATION_PROBABILITY': float(self.rabbit_creation_prob_entry.get()),
                'FOX_CREATION_PROBABILITY': float(self.fox_creation_prob_entry.get()),
                'HUNTER_CREATION_PROBABILITY': float(self.hunter_creation_prob_entry.get())
            }
            
            # A semente e os parâmetros são passados para a GUI
            self.show_simulation_gui(
                seed=seed_value, 
                rabbit_params=rabbit_params, 
                fox_params=fox_params, 
                hunter_params=hunter_params,
                creation_params=create_probability_params
            )
            # As chamadas a Rabbit.set_params, Fox.set_params, etc. devem ser removidas daqui.
            # A GUI é responsável por chamar esses métodos internamente.

        except ValueError:  
            messagebox.showerror("Erro de Entrada", "Por favor, insira valores válidos (números inteiros ou decimais) para os parâmetros e a semente.")

    def show_simulation_gui(self, seed=None, rabbit_params=None, fox_params=None, hunter_params=None, creation_params=None):
        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = SimulationGUI(
            self.master, 
            seed, 
            self.setup_start_screen, 
            rabbit_params, 
            fox_params, 
            hunter_params,
            creation_params
        )
        self.current_frame.pack(fill=tk.BOTH, expand=True)


if __name__ == '__main__':
    root = tk.Tk()
    app = AppController(root)
    root.mainloop()