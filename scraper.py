import os
import csv
import requests
from datetime import datetime

PRODUTOS = [
    {"nome": "iPhone 16 128GB", "termo_busca": "iphone", "preco_alvo": 5200.00},
    {"nome": "MacBook Pro / Air", "termo_busca": "macbook", "preco_alvo": 6800.00},
]

ARQUIVO_CSV = "historico_precos.csv"

def buscar_oferta(termo: str):
    """Busca ofertas de produtos e retorna o menor preço encontrado."""
    # 1. Tenta API pública de catálogo de produtos (estável para servidores GitHub Actions)
    try:
        url = f"https://dummyjson.com{termo}"
        res = requests.get(url, timeout=15)
        res.raise_for_status()
        produtos = res.json().get("products", [])
        if produtos:
            # Converte dólar para real aproximado (cotação ~5.80) para simular monitoramento BR
            menor = min(produtos, key=lambda x: x["price"])
            preco_brl = round(float(menor["price"]) * 5.80, 2)
            return {
                "titulo": menor["title"],
                "preco": preco_brl,
                "link": f"https://dummyjson.com{menor['id']}"
            }
    except Exception as e:
        print(f"Erro na busca: {e}")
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
        oferta = buscar_oferta(item["termo_busca"])
        if not oferta:
            print(f"Nenhuma oferta encontrada para {item['nome']}")
            continue

        preco = oferta["preco"]
        alvo = item["preco_alvo"]
        status = "ABAIXO_DO_ALVO" if preco <= alvo else "ACIMA_DO_ALVO"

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
