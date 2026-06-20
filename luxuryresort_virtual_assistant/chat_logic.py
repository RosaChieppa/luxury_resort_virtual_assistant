import os
import resend
from ollama import AsyncClient

class ChatLogic:
    def __init__(self, resend_key: str):
        resend.api_key = resend_key
        self.model_name = "luna-resort"  # Modello personalizzato dal tuo Modelfile
        self.knowledge_base = self._load_knowledge_base()
        
        # Prompt di sistema rigido per focalizzare il modello solo sulle risposte testuali
        self.context_prompt = {
            "role": "system",
            "content": (
                "Sei Luna, l'assistente virtuale d'élite di 'Luxury Dog Resort Italia'. "
                "Il tuo tono deve essere cordiale, professionale, raffinato ed empatico.\n\n"
                "Utilizza RIGOROSAMENTE questo contesto aziendale per rispondere in modo dettagliato "
                "alle domande dell'utente. Non inventare servizi o prezzi non presenti:\n"
                f"{self.knowledge_base}"
            )
        }

    def _load_knowledge_base(self) -> str:
        """Legge i file di testo della cartella kb e li unisce in una stringa."""
        content = ""
        file_paths = ["./kb/Info.txt", "./kb/more_info.txt"]
        for path in file_paths:
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    content += f.read() + "\n\n"
        return content

    def send_email(self, name: str, email: str) -> str:
        """Esegue l'invio reale della mail tramite l'SDK di Resend"""
        if not resend.api_key or resend.api_key.strip() == "":
            return "Invio simulato: Brochure preparata correttamente (Configura la chiave RESEND_KEY nel file .env per l'invio reale)."
            
        try:
            resend.Emails.send(
                {
                    "from": "onboarding@resend.dev",
                    "to": email,
                    "subject": "Benvenuto nel lusso a 4 zampe - Luxury Dog Resort",
                    "html": f"""
                <p>Gentile {name},<br/><br/>
                Grazie per l'interesse dimostrato nei confronti del nostro <strong>Luxury Dog Resort Italia</strong>.<br/>
                Ecco le informazioni richieste sulle nostre Suite Royal ed Executive, i trattamenti Spa all'ozono e i nostri menu gourmet.<br/><br/>
                Il benessere del tuo fedele compagno è la nostra missione aziendale.<br/><br/>
                A presto,<br/>
                <em>Il Team del Luxury Dog Resort Italia</em>
                </p>
                """,
                }
            )
            return f"Email con brochure inviata con successo all'indirizzo {email}."
        except Exception as e:
            return f"Errore tecnico nell'invio dell'email: {str(e)}"

    async def process_message(self, user_message: str, history: list) -> str:
        """Genera la risposta testuale d'élite basandosi esclusivamente sulla conoscenza locale"""
        if not history:
            history.append(self.context_prompt)

        history.append({"role": "user", "content": user_message})

        try:
            # Chiamata asincrona standard a Ollama: focalizzazione massima sul testo
            response = await AsyncClient().chat(
                model=self.model_name,
                messages=history
            )
            
            assistant_response = response.get("message", {}).get("content", "")
            
            if not assistant_response.strip():
                assistant_response = "Mi scusi, sto verificando i registri interni del resort. Potrebbe ripetere la richiesta?"

            history.append({"role": "assistant", "content": assistant_response})
            return assistant_response

        except Exception as e:
            if history and history[-1]["role"] == "user":
                history.pop()
            return f"Mi scusi, si è verificato un problema di comunicazione con i nostri sistemi locali: {str(e)}"

