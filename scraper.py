import os
import requests
import pandas as pd
from datetime import datetime

CATEGORIAS = [
    {"nome": "Smartphone / iPhone", "categoria": "smartphones", "preco_alvo": 5200.00},
    {"nome": "Notebook / MacBook", "categoria": "laptops", "preco_alvo": 6800.00},
]

ARQUIVO_CSV = "historico_precos.csv"


def buscar_oferta(categoria: str):
    """Consulta catálogo público por categoria e retorna o item de menor preço."""
    url = "https://dummyjson.com" + f"/products/category/{categoria}"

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
                "link": f"https://dummyjson.com{menor['id']}",
            }
    except Exception as e:
        print(f"Erro na busca ({categoria}): {e}")
    return None


def salvar_historico(registro: dict):
    df_novo = pd.DataFrame([registro])
    if os.path.isfile(ARQUIVO_CSV):
        df_existente = pd.read_csv(ARQUIVO_CSV)
        df_final = pd.concat([df_existente, df_novo], ignore_index=True)
    else:
        df_final = df_novo

    df_final.to_csv(ARQUIVO_CSV, index=False, encoding="utf-8")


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
            "link": "https://dummyjson.com" + f"/products/{menor['id']}",

        })


if __name__ == "__main__":
    executar_monitoramento()
