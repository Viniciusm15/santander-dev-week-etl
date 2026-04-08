# Santander Dev Week — Pipeline ETL com IA
# CSV completo + Groq (gratuito) para geração de mensagens

# ==============================================================
# CONFIGURAÇÃO
# ==============================================================
# Instale as dependências antes de rodar:
#   py -3.12 -m pip install pandas groq python-dotenv
#
# Crie um arquivo .env na raiz do projeto com:
#   GROQ_API_KEY=sua-chave-aqui
#
# Obtenha sua chave gratuita em: console.groq.com
# ==============================================================

import os
import json
import logging
import pandas as pd
from groq import Groq
from dotenv import load_dotenv
from datetime import datetime
from pathlib import Path

# Carrega variáveis do .env
load_dotenv()

# Logging básico
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger(__name__)

# ------------------------------------------------------------------
# ETAPA 1 — EXTRAÇÃO  (Extract)
# ------------------------------------------------------------------

def extrair_usuarios(caminho_csv: str) -> list[dict]:
    """Lê o CSV de usuários e retorna lista de dicionários."""
    log.info("▶ Iniciando extração de '%s'", caminho_csv)

    df = pd.read_csv(caminho_csv)

    colunas_obrigatorias = {"nome", "conta", "cartao"}
    faltando = colunas_obrigatorias - set(df.columns.str.lower())
    if faltando:
        raise ValueError(f"Colunas obrigatórias ausentes no CSV: {faltando}")

    df.columns = df.columns.str.lower().str.strip()
    df.dropna(subset=["nome"], inplace=True)

    usuarios = df.to_dict(orient="records")
    log.info("✔ %d usuários extraídos com sucesso.", len(usuarios))
    return usuarios


# ------------------------------------------------------------------
# ETAPA 2 — TRANSFORMAÇÃO  (Transform)
# ------------------------------------------------------------------

def gerar_mensagem_ia(usuario: dict, client: Groq) -> str:
    """Chama o Groq para gerar mensagem personalizada."""
    prompt = (
        f"Você é um especialista financeiro do Santander. "
        f"Crie UMA mensagem curta (máximo 2 frases) e personalizada "
        f"incentivando o cliente '{usuario['nome']}', titular do cartão "
        f"{usuario['cartao']} e conta {usuario['conta']}, a investir mais. "
        f"Seja direto, amigável e use linguagem brasileira informal."
    )

    resposta = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150,
    )
    return resposta.choices[0].message.content.strip()


def transformar_usuarios(usuarios: list[dict]) -> list[dict]:
    """Enriquece cada usuário com uma mensagem personalizada gerada pela IA."""
    log.info("▶ Iniciando transformação — gerando mensagens com IA (Groq)...")

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "Variável de ambiente GROQ_API_KEY não definida.\n"
            "Crie um arquivo .env com: GROQ_API_KEY=sua-chave-aqui\n"
            "Obtenha sua chave gratuita em: console.groq.com"
        )

    client = Groq(api_key=api_key)
    usuarios_enriquecidos = []

    for i, usuario in enumerate(usuarios, 1):
        log.info("  Gerando mensagem para %s (%d/%d)...", usuario["nome"], i, len(usuarios))
        try:
            mensagem = gerar_mensagem_ia(usuario, client)
            usuario["mensagem_ia"] = mensagem
            log.info("  ✔ %s", mensagem[:70] + "..." if len(mensagem) > 70 else mensagem)
        except Exception as e:
            log.warning("  ✖ Erro para %s: %s", usuario["nome"], e)
            usuario["mensagem_ia"] = "Mensagem não disponível no momento."

        usuarios_enriquecidos.append(usuario)

    log.info("✔ Transformação concluída: %d usuários enriquecidos.", len(usuarios_enriquecidos))
    return usuarios_enriquecidos


# ------------------------------------------------------------------
# ETAPA 3 — CARREGAMENTO  (Load)
# ------------------------------------------------------------------

def carregar_resultados(usuarios: list[dict], pasta_saida: str = "output") -> None:
    """Salva os dados enriquecidos em CSV e JSON na pasta de saída."""
    log.info("▶ Iniciando carregamento dos resultados...")

    Path(pasta_saida).mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    caminho_csv = f"{pasta_saida}/usuarios_enriquecidos_{timestamp}.csv"
    pd.DataFrame(usuarios).to_csv(caminho_csv, index=False, encoding="utf-8-sig")
    log.info("  ✔ CSV salvo em: %s", caminho_csv)

    caminho_json = f"{pasta_saida}/usuarios_enriquecidos_{timestamp}.json"
    with open(caminho_json, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, ensure_ascii=False, indent=2)
    log.info("  ✔ JSON salvo em: %s", caminho_json)

    print("\n" + "=" * 60)
    print("RELATÓRIO — MENSAGENS GERADAS")
    print("=" * 60)
    for u in usuarios:
        print(f"\n👤 {u['nome']} | Conta: {u['conta']} | Cartão: {u['cartao']}")
        print(f"💬 {u['mensagem_ia']}")
    print("\n" + "=" * 60)
    log.info("✔ Carregamento concluído.")


# ------------------------------------------------------------------
# PIPELINE PRINCIPAL
# ------------------------------------------------------------------

def main():
    print("\n🚀 Santander Dev Week — Pipeline ETL com IA (Groq)\n")
    usuarios = extrair_usuarios("usuarios.csv")
    usuarios_enriquecidos = transformar_usuarios(usuarios)
    carregar_resultados(usuarios_enriquecidos)
    print("\n✅ Pipeline ETL finalizado com sucesso!\n")


if __name__ == "__main__":
    main()
