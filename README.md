# 🐾 Luxury Dog Resort - Virtual Assistant (Luna)

Un assistente virtuale d'élite a 5 stelle per la gestione dei clienti del resort canino di lusso, sviluppato in **Python** con **Ollama** (LLM locale) e **Chainlit**.

## 🚀 Funzionalità
- **RAG Locale**: Risposte precise basate su file di testo aziendali (`kb/`) senza allucinazioni.
- **Interfaccia Elegante**: Pulsanti d'azione rapida per Suite, Spa e Menu Gourmet.
- **Automazione Spedizione**: Richiesta e invio reale della brochure tramite l'SDK di **Resend**.

## 🛠️ Requisiti Tecnici
- Python 3.10+ con gestione dipendenze via **Poetry**.
- Ollama installato in locale con il modello `llama3.1`.

## 📦 Installazione e Avvio

1. **Clona il progetto ed entra nella cartella:**
   ```bash
   git clone https://github.com
   cd TUO_REPOSITORIO
   ```

2. **Crea il modello personalizzato in Ollama:**
   ```bash
   ollama create luna-resort -f ./Modelfile
   ```

3. **Installa le dipendenze con Poetry:**
   ```bash
   poetry install
   ```

4. **Configura le credenziali:**
   Rinomina il file `.env.example` in `.env` e inserisci la tua chiave API di Resend.

5. **Avvia l'applicazione:**
   ```bash
   poetry run chainlit run luxuryresort_virtual_assistant/__init__.py -w --port 8080
   ```
