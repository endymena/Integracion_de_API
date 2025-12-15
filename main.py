#fase 1 - importar librerias
import os
from datenv import load_dotenv
load_dotenv()

#fase 2 - guardar los datos del .env en sus respectivas variables
key: str = os.environ.get("GOOGLE_GEMINI_KEY")

#fase 3 - crear la conexion
client = genai_client(key)   
model = "gemini-2.5-flash"
chat = client.chats.create(model)

#fase 4 - configuramos el loop principal
while True:
    mensaje: str = input(">")
    if mensaje == "exit".lower():
        break
    respuesta = chat.send_message_stream(mensaje=)
    print(respuesta.text)
    
    

