# 🚀 Santander Dev Week — Pipeline ETL com IA

Pipeline ETL (Extração, Transformação e Carregamento) desenvolvido em Python que utiliza a API do **Groq** (gratuita) com o modelo **LLaMA 3** para gerar mensagens financeiras personalizadas para clientes bancários.

## 📊 Arquitetura do Pipeline

```
📄 usuarios.csv          🔄 Groq + LLaMA 3         📦 Output
┌─────────────────┐      ┌─────────────────┐      ┌─────────────────┐
│   EXTRAÇÃO      │ ──▶  │  TRANSFORMAÇÃO  │ ──▶  │  CARREGAMENTO   │
│                 │      │                 │      │                 │
│ • Lê o CSV      │      │ • Prompt por    │      │ • Salva CSV     │
│ • Valida colunas│      │   usuário       │      │ • Salva JSON    │
│ • Retorna lista │      │ • Enriquece     │      │ • Exibe relatório│
└─────────────────┘      └─────────────────┘      └─────────────────┘
```

## 📁 Estrutura do Projeto

```
santander-dev-week-etl/
├── SantanderDevWeek_ETL.ipynb  # Notebook Jupyter (principal)
├── etl_pipeline.py              # Script Python equivalente
├── usuarios.csv                 # Dados de entrada
├── .env                         # Chave da API (NÃO commitar!)
├── .gitignore                   # Ignora .env e output/
├── output/                      # Gerado automaticamente
│   ├── usuarios_enriquecidos_*.csv
│   └── usuarios_enriquecidos_*.json
├── requirements.txt
└── README.md
```

## ⚙️ Como Executar

### 1. Clone o repositório
```bash
git clone https://github.com/SEU_USUARIO/santander-dev-week-etl.git
cd santander-dev-week-etl
```

### 2. Instale as dependências
```bash
py -3.12 -m pip install -r requirements.txt
```

### 3. Obtenha sua chave gratuita do Groq
Acesse **console.groq.com** → **API Keys** → **Create API Key**

### 4. Crie o arquivo `.env`
```
GROQ_API_KEY=gsk_sua-chave-aqui
```

### 5. Execute
```bash
py -3.12 etl_pipeline.py
```

## 📋 Exemplo de Saída

| Nome | Conta | Cartão | Mensagem IA |
|------|-------|--------|-------------|
| Ana Souza | CC-001234 | Gold | Ei, Ana! Seu cartão Gold já te dá ótimas vantagens — que tal fazer seu dinheiro render mais com os investimentos do Santander? |
| Carlos Mendes | CC-005678 | Platinum | Carlos, clientes Platinum como você merecem rentabilidade Platinum também — conheça agora as opções exclusivas do Santander! |

## 🛠️ Tecnologias

- **Python 3.12**
- **pandas** — manipulação de dados
- **groq** — integração com LLaMA 3 via Groq (gratuito)
- **python-dotenv** — gerenciamento de variáveis de ambiente

## 📚 Conceitos Demonstrados

- Fluxo ETL completo em Python
- Integração com API de LLM (Groq + LLaMA 3)
- Tratamento de erros e logging
- Boas práticas de segurança (variáveis de ambiente com `.env`)
- Exportação em múltiplos formatos (CSV e JSON)

## ⚠️ Segurança

**Nunca** adicione sua chave da API diretamente no código. Use sempre o arquivo `.env`:

```
# .env (NÃO commite este arquivo!)
GROQ_API_KEY=gsk_...
```

---
*Desenvolvido como projeto de portfólio — Santander Dev Week | Ciência de Dados com Python*
