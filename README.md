# Daily Diet Flask API

API REST simples desenvolvida em Flask para registrar e gerenciar refeições, permitindo informar se cada refeição está dentro ou fora da dieta.

O projeto utiliza Flask-SQLAlchemy com SQLite e oferece operações básicas de criação, consulta, atualização e exclusão de refeições.

## Tecnologias

- Python 3.11+
- Flask 2.3.0
- Flask-SQLAlchemy 3.1.1
- SQLite
- uv ou pip para gerenciamento de dependências

## Estrutura do projeto

```text
daily_diet_flask_api/
├── app.py                  # Aplicação Flask e rotas da API
├── database.py             # Instância do SQLAlchemy
├── models/
│   └── refeicao.py         # Modelo Refeicao
├── instance/
│   └── database.db         # Banco SQLite
├── pyproject.toml          # Metadados e dependências do projeto
├── requirements.txt        # Dependências para instalação com pip
└── uv.lock                 # Dependências bloqueadas pelo uv
```

## Pré-requisitos

- Python 3.11 ou superior
- `uv` (opcional) ou `pip`

## Instalação

Clone o repositório e acesse a pasta do projeto:

```bash
git clone https://github.com/Wanderson-Fer/daily_diet_flask_api.git
cd daily_diet_flask_api
```

### Opção 1: usando uv

```bash
uv sync
```

Para executar os próximos comandos no ambiente criado pelo uv:

```bash
uv run python app.py
```

### Opção 2: usando um ambiente virtual e pip

No Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

No Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Configuração do banco de dados

A aplicação usa o arquivo SQLite `instance/database.db`.

Na primeira execução, crie a tabela a partir de um terminal:

```bash
python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

Com o ambiente ativado pelo uv, use:

```bash
uv run python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

## Executando a API

Com o ambiente virtual ativo:

```bash
python app.py
```

Ou com o Flask CLI:

```bash
flask --app app run
```

Por padrão, a API ficará disponível em `http://127.0.0.1:5000`.

## Modelo de dados

| Campo | Tipo | Obrigatório | Descrição |
| --- | --- | :---: | --- |
| `id` | Inteiro | Gerado | Identificador da refeição |
| `nome` | Texto, até 64 caracteres | Sim | Nome da refeição |
| `descricao` | Texto, até 128 caracteres | Não | Detalhes da refeição |
| `data_hora` | Texto, até 64 caracteres | Não | Data e hora da refeição |
| `na_dieta` | Booleano | Não | Indica se a refeição está dentro da dieta |

## Endpoints

### Criar refeição

```http
POST /refeicao
Content-Type: application/json
```

Exemplo:

```json
{
  "nome": "Café da manhã",
  "descricao": "Ovos com aveia",
  "data_hora": "2026-12-31 07:30",
  "na_dieta": true
}
```

Resposta de sucesso:

```json
{
  "message": "Refeição registrada com sucesso"
}
```

### Listar todas as refeições

```http
GET /refeicoes
```

Exemplo de resposta:

```json
[
  {
    "refeicao": "Café da manhã",
    "descricao": "Ovos com aveia",
    "data_hora": "2026-12-31 07:30",
    "na_dieta": "sim"
  }
]
```

### Obter uma refeição

```http
GET /refeicao/{id}
```

Exemplo de resposta:

```json
{
  "refeicao": "Café da manhã",
  "descricao": "Ovos com aveia",
  "data_hora": "2026-12-31 07:30",
  "na_dieta": "sim"
}
```

### Atualizar uma refeição

```http
PUT /refeicao/{id}
Content-Type: application/json
```

Exemplo:

```json
{
  "nome": "Almoço",
  "descricao": "Frango, arroz e salada",
  "data_hora": "2026-12-31 12:30",
  "na_dieta": true
}
```

O campo `nome` é necessário para a atualização. Os demais campos são opcionais e podem ser enviados somente quando quiserem ser alterados.

### Excluir uma refeição

```http
DELETE /refeicao/{id}
```

## Códigos de resposta

| Status | Situação |
| --- | --- |
| `200` | Operação realizada com sucesso |
| `400` | Dados de entrada inválidos ao criar uma refeição |
| `404` | Refeição não encontrada |

## Exemplo com curl

Criar uma refeição:

```bash
curl -X POST "http://127.0.0.1:5000/refeicao" \
  -H "Content-Type: application/json" \
  -d "{\"nome\":\"Café da manhã\",\"descricao\":\"Ovos com aveia\",\"data_hora\":\"2026-12-31 07:30\",\"na_dieta\":true}"
```

Listar as refeições:

```bash
curl "http://127.0.0.1:5000/refeicoes"
```

Consultar uma refeição:

```bash
curl "http://127.0.0.1:5000/refeicao/1"
```

Atualizar uma refeição:

```bash
curl -X PUT "http://127.0.0.1:5000/refeicao/1" \
  -H "Content-Type: application/json" \
  -d "{\"nome\":\"Almoço\",\"na_dieta\":true}"
```

Excluir uma refeição:

```bash
curl -X DELETE "http://127.0.0.1:5000/refeicao/1"
```

> README criado com auxílio do Copilot (Apenas o README)