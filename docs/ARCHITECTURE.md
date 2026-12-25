# Arquitetura e limites do protótipo

O projeto usa arquitetura hexagonal (Ports & Adapters) em um único pacote Python. O domínio e os casos de uso não importam Azure, bibliotecas de visão computacional, banco de dados ou frameworks web. Adaptadores concretos implementam contratos definidos pela aplicação.

```mermaid
flowchart LR
    HTTP[Adaptador de entrada: API futura] --> UC[Casos de uso]
    NB[Adaptador de entrada: notebook ou CLI] --> UC
    UC --> PORT[Porta de saída: AnomalyDetector]
    PORT -. implementada por .-> RANGE[Adaptador: limites configurados]
    PORT -. implementação futura .-> ML[Adaptador: modelo estatístico/ML]
    UC --> DOMAIN[Domínio: medições e candidatos]
    RANGE --> DOMAIN
    ML --> DOMAIN
```

## Estrutura

- `src/assistente_medico/domain/`: entidades e invariantes sem dependências externas.
- `src/assistente_medico/application/ports/`: protocolos que definem as dependências externas.
- `src/assistente_medico/application/use_cases/`: coordenação dos fluxos da aplicação.
- `src/assistente_medico/adapters/`: integrações e algoritmos concretos substituíveis.
- `tests/`: testes unitários sem chamadas à nuvem nem dados de pacientes.
- `docs/`: decisões de arquitetura, plano e documentação técnica.
- `data/raw/`: espaço local para datasets; arquivos brutos não devem ser versionados.

## Fluxo vertical inicial

`AnalyzeVitalMeasurements` recebe medições e delega a avaliação à porta `AnomalyDetector`. O adaptador `ConfiguredRangeAnomalyDetector` demonstra a substituição da implementação sem alterar o caso de uso. Os limites são entrada didática explícita: não existem valores clínicos embutidos, inferência diagnóstica ou acionamento real de alertas.

## Regras de dependência

1. `domain` não importa `application`, `adapters` ou frameworks.
2. `application` depende do domínio e de protocolos; não instancia serviços externos.
3. `adapters` dependem dos contratos e do domínio para implementar integrações.
4. Integrações de nuvem, persistência e API só entram quando houver um fluxo concreto e testes isolados.
5. Um candidato a anomalia é um achado para revisão humana, não um diagnóstico nem uma decisão clínica.

## Segurança e dados

- Não versionar `.env`, chaves, tokens, connection strings, áudios, vídeos ou dados pessoais de pacientes.
- Usar dados sintéticos ou datasets públicos autorizados durante o desenvolvimento.
- Remover identificadores e limitar retenção antes de qualquer experimento com dados sensíveis.
- Manter credenciais fora do Git e usar configuração local documentada em `.env.example` quando as integrações forem implementadas.
- Não enviar alerta clínico real nem apresentar a saída deste protótipo como recomendação médica.

## Execução local

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest -q
```
