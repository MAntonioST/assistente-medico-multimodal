# 🏥 Assistente Médico Multimodal - Tech Challenge Fase 4

Este repositório contém o código-fonte e a documentação da **Fase 4** do Tech Challenge da Pós-Graduação em IA para Devs da FIAP. 

O projeto evolui o Assistente Médico (anteriormente focado em LLMs e texto) para um **Sistema Multimodal**, integrando visão computacional, processamento de áudio em nuvem e análise de séries temporais para monitorar pacientes e identificar sinais precoces de risco em tempo real.

## 🎯 Objetivos do Projeto
Realizar a fusão de diferentes tipos de dados médicos para apoiar a decisão clínica através de três pilares principais:
1. **Análise de Vídeo:** Monitoramento de sessões de fisioterapia e cirurgias.
2. **Análise de Áudio:** Detecção de sintomas vocais (fadiga, disartria) em consultas.
3. **Detecção de Anomalias:** Monitoramento contínuo de sinais vitais e geração de alertas.

## 🧩 Módulos e Arquitetura

### 📹 1. Módulo de Visão Computacional (Vídeo)
Processamento de vídeos clínicos para detectar movimentos anômalos ou eventos fora do padrão.
* **Tecnologias:** YOLOv8 (detecção de objetos/áreas) e OpenPose (análise postural).
* **Casos de uso:** Avaliação de postura em fisioterapia e detecção de anomalias em procedimentos.

### 🎙️ 2. Módulo de Processamento de Áudio (Voz)
Análise de gravações de consultas médicas para extrair insights clínicos da fala do paciente.
* **Tecnologias:** Azure Cognitive Services.
* **Serviços:** *Azure Speech to Text* (transcrição) e *Azure Text Analytics* (extração de termos críticos e sentimentos).

### 📈 3. Módulo de Detecção de Anomalias (Séries Temporais)
Monitoramento de dados contínuos para alertar a equipe médica sobre desvios perigosos.
* **Dados monitorados:** Sinais vitais (batimentos, pressão, oxigenação), evolução de prescrições e movimentação.
* **Ação:** Geração de alertas automáticos em tempo real.

## 🛠️ Tecnologias Utilizadas
* **Linguagem:** Python
* **Visão Computacional:** OpenCV, YOLOv8, OpenPose
* **Nuvem & NLP:** Microsoft Azure (Speech to Text, Text Analytics)
* **Dados & ML:** Pandas, Scikit-Learn (para anomalias em séries temporais)
* **Ambiente:** Google Colab (GPU) e VS Code

## 📂 Estrutura do Repositório
```text
assistente-medico-multimodal/
├── data/
│   ├── raw/
│   │   ├── audios/         # Gravações de consultas (wav/mp3)
│   │   ├── sinais_vitais/  # Datasets de séries temporais (csv)
│   │   └── videos/         # Vídeos clínicos e de fisioterapia (mp4)
├── docs/                   # Relatório técnico e documentação
├── notebooks/              # Notebooks Jupyter/Colab para experimentação
├── src/                    # Scripts Python principais
└── README.md
```

## 🚀 Como Executar
*(Instruções detalhadas serão adicionadas conforme o desenvolvimento dos módulos)*

1. Clone o repositório:
   ```bash
   git clone https://github.com/SEU_USUARIO/assistente-medico-multimodal.git
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure as credenciais do Azure no arquivo `.env`.

## 📺 Demonstração
[![Vídeo de Demonstração](https://img.shields.io/badge/YouTube-Assistir_Demonstração-red?style=for-the-badge&logo=youtube)](LINK_DO_SEU_VIDEO_AQUI)

---
**Autor:** Marco Antonio Teixeira  
**Instituição:** FIAP - Pós-Graduação em Inteligência Artificial para Devs
