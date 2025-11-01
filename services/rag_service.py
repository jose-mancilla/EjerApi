from http import client
from schemas.rag_schemas import InputMessage
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI( 
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE")
)


def get_rag_response(message: str, texto:str):

    try: 
         #Aqui llamamos al modelo y obtenemos response
         completion = client.chat.completions.create(
              model="openai/gpt-oss-20b:free",
              messages=[
                 {
                      "role":"system",
                      "content": "Eres un asistente que siempre respond een español de forma clara y breve, vas a recibir una solicitud del usuario y un texto que vas a usar como base para responder "
                  },
                  {
                       "role": "user",
                       "content": "solicitud del usuario: "+message+". texto base: "+texto 
                  }
              ]
         )
         print(completion.choices[0].message.content)
         response = completion.choices[0].message.content
         return response
         
    except Exception as e:
          print(f"Error communicating with OpenAI: {e}")
          return "Error communication with OpenAI"