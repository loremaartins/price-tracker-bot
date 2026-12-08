import os
import csv
import requests
from datetime import datetime

CATEGORIAS = [
    {"nome": "Smartphone / iPhone", "categoria": "smartphones", "preco_alvo": 5200.00},
    {"nome": "Notebook / MacBook", "categoria": "laptops", "preco_alvo": 6800.00},
]

ARQUIVO_CSV = "historico_precos.csv"

def buscar_oferta(categoria: str):
    """Consulta catálogo público por categoria e retorna o item de menor preço."""
    url = f"https://dummyjson.com{categoria}"
    try:
        res = requests.get(url, timeout=15)
        res.raise_for_status()
        produtos = res.json().get("products", [])
        if produtos:
            menor = min(produtos, key=lambda x: x["price"])
            preco_brl = round(float(menor["price"]) * 5.80, 2)
            return {
                "titulo": menor["title"],
                "preco": preco_brl,
                "link": f"https://dummyjson.com{menor['id']}"
            }
    except Exception as e:
        print(f"Erro na busca ({categoria}): {e}")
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

    for item in CATEGORIAS:
        oferta = buscar_oferta(item["categoria"])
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
