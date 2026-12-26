# Price Tracker Bot 🤖📉

Bot automatizado de monitoramento diário de preços desenvolvido em **Python**, utilizando **Pandas**, **Requests** e **GitHub Actions** para coleta agendada e registro de histórico em CSV.

## 🚀 Funcionalidades
- **Coleta Automatizada:** Consulta categorias de produtos (smartphones e notebooks) e identifica o menor preço disponível.
- **Conversão e Comparação:** Converte os valores para Real (BRL) e compara automaticamente com o preço-alvo definido.
- **Histórico Versionado:** Salva data, hora, valor encontrado, status (`ABAIXO_DO_ALVO` ou `ACIMA_DO_ALVO`) e link do produto no arquivo `historico_precos.csv`.
- **Execução na Nuvem:** Roda todos os dias de forma agendada via **GitHub Actions**, fazendo commit automático das atualizações no repositório.

## 🛠️ Tecnologias Utilizadas
- **Python 3.11**
- **Requests** (consumo de API REST)
- **Pandas** (manipulação e persistência dos dados em CSV)
- **GitHub Actions** (CI/CD e agendamento via Cron)

## ⚙️ Como Executar Localmente
1. Clone o repositório:
   ```bash
   git clone https://github.com
   cd price-tracker-bot
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Execute o script:
   ```bash
   python scraper.py
   ```

## 📅 Agendamento (GitHub Actions)
O workflow definido em `.github/workflows/monitor.yml` executa o monitoramento automaticamente todos os dias às **12:00 UTC (09:00 BRT)** e também permite execução manual pela aba **Actions**.
