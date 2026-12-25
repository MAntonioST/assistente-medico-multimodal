# 🏥 Assistente Médico Multimodal - Tech Challenge Fase 4

Este repositório contém o código-fonte e a documentação da **Fase 4** do Tech Challenge da Pós-Graduação em IA para Devs da FIAP. 

O projeto evolui o Assistente Médico (anteriormente focado em LLMs e texto) para um **Sistema Multimodal**, integrando visão computacional, processamento de áudio em nuvem e análise de séries temporais para monitorar pacientes e identificar sinais precoces de risco em tempo real.

## 🎯 Objetivos do Projeto
Realizar a fusão de diferentes tipos de dados médicos para apoiar a decisão clínica através de três pilares principais:
1. **Análise de Vídeo:** Monitoramento de sessões de fisioterapia e cirurgias.
2. **Análise de Áudio:** Detecção de sintomas vocais (fadiga, disartria) em consultas.
3. **Detecção de Anomalias:** Monitoramento contínuo de sinais vitais e geração de alertas.

## 🧩 Módulos e Arquitetura

O código está organizado como uma aplicação modular com **arquitetura hexagonal (Ports & Adapters)**. O domínio e os casos de uso ficam independentes de Azure, modelos de IA, armazenamento e frameworks; essas tecnologias entram por adaptadores substituíveis.

```mermaid
flowchart LR
    IN[API / CLI / Notebook] --> UC[Casos de uso]
    UC --> PORT[Portas de saída]
    PORT -. implementadas por .-> AD[Adaptadores: Azure / ML / persistência]
    UC --> DOM[Domínio]
    AD --> DOM
```

A primeira fatia executável demonstra detecção de desvios por limites explicitamente configurados. **É didática e não contém faixas clínicas, diagnóstico nem alertas reais.** Consulte [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) para os limites e regras de dependência.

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
├── data/raw/              # Datasets locais; não versionar dados sensíveis
├── docs/                  # Arquitetura, decisões e relatório técnico
├── notebooks/             # Experimentos reproduzíveis
├── src/assistente_medico/
│   ├── domain/             # Entidades e regras independentes
│   ├── application/        # Casos de uso e portas
│   └── adapters/           # Implementações de integrações e algoritmos
├── tests/                  # Testes automatizados
├── pyproject.toml
└── README.md
```

## 🚀 Como Executar

Requer Python 3.11 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest -q
```

No PowerShell, ative o ambiente com `.venv\Scripts\Activate.ps1`. As integrações Azure ainda não fazem parte desta fundação; não é necessário configurar credenciais para executar os testes.

## 📺 Demonstração
[![Vídeo de Demonstração](https://img.shields.io/badge/YouTube-Assistir_Demonstração-red?style=for-the-badge&logo=youtube)](LINK_DO_SEU_VIDEO_AQUI)

---
**Autor:** Marco Antonio Teixeira  
**Instituição:** FIAP - Pós-Graduação em Inteligência Artificial para Devs
