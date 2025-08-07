# start_screen.py
import tkinter as tk
from tkinter import messagebox
from randomizer import Randomizer

class StartScreen(tk.Frame):
    def __init__(self, master, start_callback):
        super().__init__(master)
        self.start_callback = start_callback
        self.master = master
        self.master.title("Início da Simulação")
        
        self.create_widgets()

    def create_widgets(self):
        title = tk.Label(self, text="Simulação de Ecossistema", font=("Arial", 24))
        title.pack(pady=20)
        
        description = tk.Label(self, text="Gerar uma nova grade ou carregar uma semente específica.")
        description.pack(pady=10)

        seed_frame = tk.Frame(self)
        seed_frame.pack(pady=10)

        tk.Label(seed_frame, text="Semente (opcional):").pack(side=tk.LEFT)
        self.seed_entry = tk.Entry(seed_frame)
        self.seed_entry.pack(side=tk.LEFT, padx=5)

        btn_start_new = tk.Button(self, text="Criar Nova Grade", command=self.start_new_simulation)
        btn_start_new.pack(pady=5)
        
        btn_start_with_seed = tk.Button(self, text="Iniciar com a Semente", command=self.start_with_seed)
        btn_start_with_seed.pack(pady=5)

    def start_new_simulation(self):
        # A semente padrão do Randomizer será usada
        self.start_callback(seed=None)

    def start_with_seed(self):
        seed_value = self.seed_entry.get().strip()
        if not seed_value:
            messagebox.showerror("Erro", "Por favor, insira um valor para a semente.")
            return

        try:
            # Tenta converter a semente para um inteiro
            seed = int(seed_value)
            self.start_callback(seed)
        except ValueError:
            messagebox.showerror("Erro", "A semente deve ser um número inteiro.")