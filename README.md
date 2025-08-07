# 🐰🦊 Simulação de Ecossistema: Coelhos, Raposas e Caçadores

Este projeto é uma **simulação interativa de ecossistema**, desenvolvida em Python com interface gráfica via Tkinter. O sistema modela as interações entre três tipos de agentes: **coelhos (presas)**, **raposas (predadores)** e **caçadores (superpredadores)**, permitindo observar a dinâmica populacional ao longo do tempo.

---

## 📌 Objetivos

- Modelar interações naturais em um ecossistema simplificado.
- Visualizar os efeitos de variações nos parâmetros populacionais (idade, reprodução, fome, etc).
- Salvar e carregar o estado inicial do campo com todos os parâmetros para reprodutibilidade da simulação.

---

## 🧠 Como funciona

Cada agente (coelho, raposa, caçador):

- Possui idade máxima, idade de reprodução, probabilidade de reprodução e comportamento específico.
- Age em uma grade bidimensional.
- Interage com os vizinhos a cada passo da simulação:
  - Coelhos se movem e se reproduzem.
  - Raposas caçam coelhos, se alimentam, envelhecem e se reproduzem.
  - Caçadores caçam raposas e coelhos, se alimentam e também se reproduzem.

A cada passo (tick), a simulação executa essas ações para todos os agentes.

---

## 🖥️ Funcionalidades

- Interface gráfica com controle dos parâmetros de cada espécie.
- Visualização em tempo real da grade do ecossistema.
- Gráfico da evolução populacional.
- Simulação passo a passo ou automática (com pausa).
- **Salvar e carregar o campo inicial + parâmetros da simulação** (JSON).
- Definição de semente para simulações reproduzíveis.

---

## 🧪 Parâmetros configuráveis

Para **coelhos, raposas e caçadores**:

- Idade máxima
- Idade de reprodução
- Probabilidade de reprodução
- Tamanho máximo da ninhada
- Probabilidade de surgimento no início

---

## ▶️ Como executar

1. Certifique-se de ter **Python 3.9+** instalado.
2. Instale os requisitos (apenas `matplotlib`, usado para gráficos):

```bash
pip install matplotlib
```

3. Execute o programa:

```bash
python main.py
```

---

## 🗃️ Estrutura dos arquivos principais

| Arquivo | Função |
|--------|--------|
| `main.py` | Interface de configuração inicial |
| `SimulationGUI.py` | Janela principal da simulação |
| `simulator.py` | Lógica principal da simulação |
| `rabbit.py` | Classe dos coelhos |
| `fox.py` | Classe das raposas |
| `hunter.py` | Classe dos caçadores |
| `field.py` | Representação da grade |
| `location.py` | Coordenadas na grade |
| `animal.py`, `actor.py` | Classes bases |

---

## 💾 Formato de salvamento `.json`

O campo salvo contém:

```json
{
  "parameters": {
    "create_probabilities": { ... },
    "rabbit_params": { ... },
    "fox_params": { ... },
    "hunter_params": { ... }
  },
  "field": [
    {"type": "Rabbit", "row": 3, "col": 5},
    {"type": "Fox", "row": 4, "col": 6}
  ]
}
```

Isso permite recriar simulações idênticas com todos os parâmetros aplicados.

---

## 🚀 Ideias para futuras melhorias

- Exportar resultados em CSV.
- Suporte a múltiplas espécies adicionais (ex: vegetação, predadores naturais de caçadores).
- Modo "experimento científico" com execução de simulações em lote.
- Análise estatística embutida dos resultados.
- Integração com inteligência artificial para tomada de decisão dos agentes.

---

## 📚 Tecnologias utilizadas

- **Python 3.9+**
- **Tkinter** – Interface gráfica
- **Matplotlib** – Gráficos populacionais
- **Programação orientada a objetos** – Arquitetura modular

---

## 🧑‍💻 Autor

Projeto desenvolvido na disciplina de **Técnicas Computacionais – 2025.1**, como exercício de simulação de sistemas complexos baseados em agentes.
