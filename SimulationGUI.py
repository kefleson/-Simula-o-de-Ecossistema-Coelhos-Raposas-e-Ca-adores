# simulation_gui.py
import tkinter as tk
from tkinter import filedialog, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from simulator import Simulator
from field import Field
from simulator_view import SimulatorView
from rabbit import Rabbit
from fox import Fox
from collections import defaultdict
from randomizer import Randomizer
from hunter import Hunter  # Importar a classe Hunter 

class SimulationGUI(tk.Frame):
    def __init__(self, master, seed=None, return_callback=None, rabbit_params=None, fox_params=None, hunter_params=None, creation_params=None):
        super().__init__(master)

        # 1. ATUALIZA OS PARÂMETROS DAS CLASSES ANTES DE CRIAR A SIMULAÇÃO
        if rabbit_params:
            # Chama o método de classe para definir os parâmetros
            Rabbit.set_params(**rabbit_params)
           
        if fox_params:
            # Chama o método de classe para definir os parâmetros
            Fox.set_params (**fox_params)
            
        if hunter_params:
            # Chama o método de classe para definir os parâmetros
            Hunter.set_params(**hunter_params)
            
          
        # 2. CONFIGURA A INTERFACE E AS VARIÁVEIS DE CONTROLE
        self.master = master
        self.master.title ("Simulação Raposas e Coelhos")
        self.return_callback = return_callback
        self.current_step = 0
        self.steps_to_run = 0
        self.is_running_many = False
        self.is_paused = False
        self.population_history = defaultdict(list)

        # 3. CRIA AS INSTÂNCIAS DO CAMPO E DO SIMULADOR
        initial_depth = 40
        initial_width = 60
        self.field_instance = Field(initial_depth, initial_width)
        self.view_instance = SimulatorView(initial_depth, initial_width)
        self.simulator = Simulator(self.field_instance, self.view_instance, seed, creation_params)
        
        # 4. ATUALIZA os parâmetros do simulador com base nos valores passados
        if creation_params:
            self.simulator.set_params(creation_params)

        self._update_population_history()

        # 5. CRIA A BARRA DE MENUS 
        self.menubar = tk.Menu(master)
        filemenu = tk.Menu(self.menubar, tearoff=0)
        filemenu.add_command(label="Salvar Grade Atual", command=self.save_current_grid)
        filemenu.add_command(label="Mostrar Gráfico de População", command=self.show_population_plot)
        filemenu.add_separator()
        filemenu.add_command(label="Salvar Campo Inicial", command=self.save_initial_field)
        filemenu.add_command(label="Carregar Campo Salvo", command=self.load_initial_field)
        filemenu.add_separator()
        filemenu.add_command(label="Sair", command=master.quit)
        self.menubar.add_cascade(label="Arquivo", menu=filemenu)
        master.config(menu=self.menubar)

        # 6. CRIA OS WIDGETS E BOTÕES DA INTERFACE
        main_frame = tk.Frame(self, padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)

        control_frame = tk.Frame(main_frame)
        control_frame.pack(side=tk.TOP, fill=tk.X)

        self.label_step = tk.Label(control_frame, text=f"Passo: {self.current_step}", font=("Arial", 12))
        self.label_step.pack(side=tk.LEFT, padx=10)
        
        button_frame = tk.Frame(control_frame)
        button_frame.pack(side=tk.RIGHT)

        if self.return_callback:
            self.btn_back = tk.Button(button_frame, text="Voltar para Tela Inicial", command=self.return_callback)
            self.btn_back.pack(side=tk.LEFT, padx=5)

        self.btn_next = tk.Button(button_frame, text="Próximo Passo", command=self.next_step)
        self.btn_next.pack(side=tk.LEFT, padx=5)

        self.btn_pause = tk.Button(button_frame, text="Pausar", command=self.pause_resume_simulation, state=tk.DISABLED)
        self.btn_pause.pack(side=tk.LEFT, padx=5)

        self.btn_reset = tk.Button(button_frame, text="Resetar", command=self.reset_simulation)
        self.btn_reset.pack(side=tk.LEFT, padx=5)

        custom_sim_frame = tk.Frame(main_frame, pady=5)
        custom_sim_frame.pack(side=tk.TOP, fill=tk.X)

        tk.Label(custom_sim_frame, text="Passos para Simular:").pack(side=tk.LEFT)
        self.steps_entry = tk.Entry(custom_sim_frame, width=10)
        self.steps_entry.insert(0, "100")
        self.steps_entry.pack(side=tk.LEFT, padx=5)
        
        self.btn_simulate = tk.Button(custom_sim_frame, text="Iniciar Simulação", command=self.start_custom_simulation)
        self.btn_simulate.pack(side=tk.LEFT, padx=5)

        self.btn_long = tk.Button(custom_sim_frame, text="Simulação Longa (4000)", command=lambda: self.start_custom_simulation(4000))
        self.btn_long.pack(side=tk.LEFT, padx=5)

        self.fig, self.ax = plt.subplots(figsize=(8, 6))
        self.canvas = FigureCanvasTkAgg(self.fig, master=main_frame)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack(fill=tk.BOTH, expand=True)

        self.draw_grid()

    def _update_population_history(self):
        self.view_instance.stats._generate_counts(self.field_instance)
        
        stats_counters = self.view_instance.stats.counters
        self.population_history['steps'].append(self.current_step)
        
        rabbit_counter = stats_counters.get(Rabbit, None)
        fox_counter = stats_counters.get(Fox, None)
        hunter_counter = stats_counters.get(Hunter, None)

        self.population_history[Rabbit.__name__].append(rabbit_counter.get_count() if rabbit_counter else 0)
        self.population_history[Fox.__name__].append(fox_counter.get_count() if fox_counter else 0)
        self.population_history[Hunter.__name__].append(hunter_counter.get_count() if hunter_counter else 0)

    def show_population_plot(self):
        if self.population_history['steps']:
            steps = self.population_history['steps']
            rabbits = self.population_history[Rabbit.__name__]
            foxes = self.population_history[Fox.__name__]
            hunters = self.population_history[Hunter.__name__]

            plt.figure(figsize=(10, 6))
            plt.plot(steps, rabbits, label='Coelhos', color='green')
            plt.plot(steps, foxes, label='Raposas', color='red')
            plt.plot(steps, hunters, label='Caçadores', color='blue') # Linha adicionada
            plt.xlabel("Passo da Simulação")
            plt.ylabel("Número de Indivíduos")
            plt.title("Evolução da População de Coelhos, Raposas e Caçadores") # Título atualizado
            plt.legend()
            plt.grid(True)
            plt.show()
        else:
            messagebox.showinfo("Gráfico", "Não há dados de simulação para gerar o gráfico.")


    def draw_grid(self):
        self.ax.clear()
        self.view_instance.show_status(self.current_step, self.field_instance, self.ax)
        self.canvas.draw()
        self.label_step.config(text=f"Passo: {self.current_step} | {self.view_instance.stats.get_population_details(self.field_instance)}")

    def next_step(self):
        self.simulator.simulate_one_step()
        self.current_step = self.simulator.step
        self.draw_grid()
        self._update_population_history()
        
    def start_custom_simulation(self, steps=None):
        if self.is_running_many:
            return
        
        if steps is None:
            try:
                steps = int(self.steps_entry.get())
                if steps <= 0:
                    messagebox.showerror("Erro de Entrada", "O número de passos deve ser um número positivo.")
                    return
            except ValueError:
                messagebox.showerror("Erro de Entrada", "Por favor, digite um número válido de passos.")
                return

        self.steps_to_run = steps
        self.is_running_many = True
        self.is_paused = False
        self.btn_pause.config(text="Pausar", state=tk.NORMAL)
        self.btn_simulate.config(state=tk.DISABLED)
        self.btn_long.config(state=tk.DISABLED)
        self.btn_next.config(state=tk.DISABLED)
        self.master.after(100, self._run_many_steps)

    def pause_resume_simulation(self):
        if self.is_paused:
            self.is_paused = False
            self.btn_pause.config(text="Pausar")
            self.master.after(100, self._run_many_steps)
        else:
            self.is_paused = True
            self.btn_pause.config(text="Continuar")

    def _run_many_steps(self):
        if not self.is_running_many or self.is_paused:
            return

        if self.steps_to_run > 0 and self.view_instance.is_viable(self.field_instance):
            self.next_step()
            self.steps_to_run -= 1
            self.master.after(100, self._run_many_steps)
        else:
            self.is_running_many = False
            self.btn_pause.config(state=tk.DISABLED)
            self.btn_simulate.config(state=tk.NORMAL)
            self.btn_long.config(state=tk.NORMAL)
            self.btn_next.config(state=tk.NORMAL)
            self.show_population_plot()
            if not self.view_instance.is_viable(self.field_instance):
                messagebox.showinfo("Simulação", "Simulação encerrada porque a população não é mais viável.")
            else:
                messagebox.showinfo("Simulação", f"Simulação concluída após {self.simulator.step - self.current_step} passos.")
            self.current_step = self.simulator.step
            self.draw_grid()

    def reset_simulation(self):
        if self.is_running_many:
            self.is_running_many = False
        
        self.is_paused = False
        self.btn_pause.config(text="Pausar", state=tk.DISABLED)
        self.btn_simulate.config(state=tk.NORMAL)
        self.btn_long.config(state=tk.NORMAL)
        self.btn_next.config(state=tk.NORMAL)
            
        self.simulator.reset()
        self.current_step = self.simulator.step
        self.population_history.clear()
        self._update_population_history()
        self.draw_grid()
        messagebox.showinfo("Simulação", "Simulação resetada.")

    def save_current_grid(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                   filetypes=[("PNG files", "*.png"), ("All files", "*.*")])
        if file_path:
            try:
                self.fig.savefig(file_path)
                messagebox.showinfo("Sucesso", f"Grade atual salva em: {file_path}")
            except Exception as e:
                messagebox.showerror("Erro", f"Não foi possível salvar o arquivo: {e}")

    def save_initial_field(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".json",
                                                   filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
                                                   initialfile="campo_inicial.json")
        if file_path:
            if self.simulator.save_initial_field(file_path):
                messagebox.showinfo("Sucesso", f"Estado do campo salvo em:\n{file_path}")
            else:
                messagebox.showerror("Erro", "Não foi possível salvar o arquivo.")

    def load_initial_field(self):
        file_path = filedialog.askopenfilename(defaultextension=".json",
                                                 filetypes=[("JSON files", "*.json"), ("All files", "*.*")])
        if file_path:
            if self.simulator.load_field_from_file(file_path):
                if self.is_running_many:
                    self.is_running_many = False
                
                self.is_paused = False
                self.btn_pause.config(text="Pausar", state=tk.DISABLED)
                self.btn_simulate.config(state=tk.NORMAL)
                self.btn_long.config(state=tk.NORMAL)
                self.btn_next.config(state=tk.NORMAL)
                    
                self.current_step = self.simulator.step
                self.population_history.clear()
                self._update_population_history()
                self.draw_grid()
                messagebox.showinfo("Sucesso", f"Campo carregado com sucesso a partir de:\n{file_path}")
            else:
                messagebox.showerror("Erro", "Não foi possível carregar o arquivo.")