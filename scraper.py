import os
import csv
import requests
from datetime import datetime

# Lista de produtos para monitorar (você pode adicionar mais depois!)
PRODUTOS = [
    {"nome": "iPhone 16 128GB", "termo_busca": "iphone 16 128gb novo", "preco_alvo": 5200.00},
    {"nome": "MacBook Air M2", "termo_busca": "macbook air m2 256gb", "preco_alvo": 6800.00},
]

ARQUIVO_CSV = "historico_precos.csv"

def buscar_menor_preco_ml(termo: str):
    """Consulta a API pública de busca do Mercado Livre Brasil para pegar o menor preço ativo."""
    url = "https://mercadolibre.com"
    params = {"q": termo, "condition": "new", "sort": "price_asc", "limit": 5}
    headers = {"User-Agent": "PriceTrackerBot/1.0"}

    try:
        response = requests.get(url, params=params, headers=headers, timeout=15)
        response.raise_for_status()
        resultados = response.json().get("results", [])

        # Filtra anúncios válidos (evita capas/acessórios muito baratos filtrando acima de R$ 1000)
        ofertas_validas = [item for item in resultados if item.get("price", 0) > 1000]

        if not ofertas_validas:
            return None

        melhor = ofertas_validas[0]
        return {
            "titulo": melhor.get("title"),
            "preco": float(melhor.get("price")),
            "link": melhor.get("permalink"),
        }
    except Exception as e:
        print(f"Erro ao buscar '{termo}': {e}")
        return None

def salvar_historico(registro: dict):
    arquivo_existe = os.path.isfile(ARQUIVO_CSV)
    campos = ["data_hora", "produto", "preco_encontrado", "preco_alvo", "status", "titulo_anuncio", "link"]

    with open(ARQUIVO_CSV, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        if not arquivo_existe:
            writer.writeheader()
        writer.writerow(registro)

def executar_monitoramento():
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"=== Iniciando monitoramento em {agora} ===")

    for item in PRODUTOS:
        oferta = buscar_menor_preco_ml(item["termo_busca"])
        if not oferta:
            print(f"Nenhuma oferta encontrada para {item['nome']}")
            continue

        preco = oferta["preco"]
        alvo = item["preco_alvo"]
        status = "ABAIXO_DO_ALVO 🔥" if preco <= alvo else "ACIMA_DO_ALVO"

        print(f"[{item['nome']}] Menor preço: R$ {preco:.2f} | Alvo: R$ {alvo:.2f} -> {status}")

        salvar_historico({
            "data_hora": agora,
            "produto": item["nome"],
            "preco_encontrado": f"{preco:.2f}",
            "preco_alvo": f"{alvo:.2f}",
            "status": status,
            "titulo_anuncio": oferta["titulo"],
            "link": oferta["link"],
        })

if __name__ == "__main__":
    executar_monitoramento()
