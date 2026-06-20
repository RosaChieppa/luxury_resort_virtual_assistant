import os  
import chainlit as cl  
from dotenv import load_dotenv  
from luxuryresort_virtual_assistant.chat_logic import ChatLogic  

load_dotenv()
RESEND_KEY = os.getenv('RESEND_KEY')     

@cl.on_chat_start
async def on_chat_start():
    actions = [
        cl.Action(name="action_suite", value="suite", label="🏢 Visualizza Suite", payload={}),
        cl.Action(name="action_spa", value="spa", label="🧼 Servizi Spa", payload={}),
        cl.Action(name="action_brochure", value="brochure", label="📩 Richiedi Brochure", payload={}),
        cl.Action(name="action_gourmet", value="gourmet", label="🥩 Menu Gourmet", payload={}),
    ]

    await cl.Message(
        author="Luxury Dog Resort",
        content="Benvenuto al Luxury Dog Resort! 🐾 Sono Luna, l'assistente virtuale d'élite della struttura.\n\nScegli una delle opzioni rapide qui sotto per iniziare oppure scrivi liberamente:",
        actions=actions
    ).send()

    cl.user_session.set("chat_logic", ChatLogic(resend_key=RESEND_KEY))
    cl.user_session.set("history", [])

@cl.action_callback("action_suite")
async def on_action_suite(action: cl.Action):
    await action.remove() 
    await handle_interaction("Quali suite avete a disposizione nel resort e quali sono i prezzi?")

@cl.action_callback("action_spa")
async def on_action_spa(action: cl.Action):
    await action.remove()
    await handle_interaction("Quali trattamenti offrite nel pacchetto Dog Wellness Spa?")

@cl.action_callback("action_gourmet")
async def on_action_gourmet(action: cl.Action):
    await action.remove()
    await handle_interaction("Che tipo di cibo preparate per i cani? Gestite le intolleranze?")

@cl.action_callback("action_brochure")
async def on_action_brochure(action: cl.Action):
    await action.remove()
    # Attiviamo lo stato di isolamento per catturare l'email direttamente via codice
    cl.user_session.set("awaiting_email", True)
    await cl.Message(
        author="Luxury Dog Resort", 
        content="Certamente, sarà un autentico piacere inviarLe la nostra brochure esclusiva.\n\n**Per procedere, digiti qui sotto il Suo indirizzo email:**"
    ).send()

async def handle_interaction(user_text: str):
    await cl.Message(author="User", content=user_text).send()
    
    msg_attesa = cl.Message(author="Luxury Dog Resort", content="*Luna sta consultando i registri del resort... 🐾*")
    await msg_attesa.send()
    
    chat_logic = cl.user_session.get("chat_logic")
    history = cl.user_session.get("history")
    
    response = await chat_logic.process_message(user_text, history)
    
    msg_attesa.content = response
    await msg_attesa.update()

@cl.on_message
async def main(message: cl.Message):
    user_message = message.content
    chat_logic = cl.user_session.get("chat_logic")
    
    # 🌟 GESTIONE DIRETTA EMAIL: Se aspettavamo l'email, la elaboriamo via codice senza confondere Ollama
    if cl.user_session.get("awaiting_email"):
        cl.user_session.set("awaiting_email", False)
        
        msg_attesa = cl.Message(author="Luxury Dog Resort", content="*Luna sta inoltrando la richiesta ai sistemi di spedizione... 🐾*")
        await msg_attesa.send()
        
        # Chiamata diretta alla funzione di invio mail
        status_email = chat_logic.send_email(name="Gentile Ospite", email=user_message.strip())
        
        # Risposta di cortesia finale
        msg_attesa.content = f"La Sua richiesta è stata elaborata con successo.\n\n*🐾 {status_email}*\n\nDesidera informazioni su altri servizi del nostro Resort?"
        await msg_attesa.update()
        return

    # Flusso di dialogo standard gestito da Ollama per domande generiche
    msg_attesa = cl.Message(author="Luxury Dog Resort", content="*Luna sta elaborando la richiesta... 🐾*")
    await msg_attesa.send()
    
    history = cl.user_session.get("history")
    response = await chat_logic.process_message(user_message, history)
    
    msg_attesa.content = response
    await msg_attesa.update()
