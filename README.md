# Pipeline de Ingestão e Qualidade de Dados (Python & SQL)
![CI Status](https://github.com/isaqueabednego/pipeline-qualidade-dados/actions/workflows/ci.yml/badge.svg)

Pipeline ETL modular construído em Python puro e SQLite para ingestão diária de clientes (CSV) e pedidos (JSON), aplicando validação de domínio orientada a objetos, quarentena de registros corrompidos e carga idempotente.

## Arquitetura & Decisões Técnicas
- **Extração Polimórfica (`src/extract/`):** Contrato abstrato (`ExtratorBase`) com implementações especializadas (`ExtratorCSV`, `ExtratorJSON`) e tratamento de encoding/arquivos ausentes.
- **Modelagem & Validação (`src/models/`):** Entidades `@dataclass` (`Cliente`, `Pedido`) com tipagem estática e regras de negócio encapsuladas no `__post_init__`.
- **Qualidade & Quarentena (`src/transform/`):** Deduplicação em memória ($O(1)$ via `set`), logs estruturados (`logging`) e desvio de registros inválidos para `data/quarantine/erros_quarentena.csv`.
- **Carga Idempotente (`src/load/`):** Persistência relacional em SQLite com integridade referencial (`PRAGMA foreign_keys = ON`), queries parametrizadas e `UPSERT` (`ON CONFLICT DO UPDATE`).

## Como Executar Localmente
```bash
# 1. Criar e ativar ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Gerar massa de dados brutos e executar o pipeline
python scripts/gerar_dados_brutos.py
python main.py

# 4. Rodar suíte de testes unitários
pytest -v