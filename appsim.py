# Importar las herramientas necesarias
#from openai import OpenAI
#from dotenv import load_dotenv

## SIMULACION DE CONSULTA CON LA API OPENAI##
# Cargar las variables del archivo .env
#load_dotenv()

# Crear el cliente de OpenAI
#client = OpenAI()

#response = client.responses.create(
#    model="gpt-6.3-astra",
#    input="que tema te gustaria comprender hoy?"
#)

#print(response.output_text)

def recibir_tema():
    print("¡Hola! Bienvenido a tu tutor de aprendizaje.")
    tema = input("¿Qué tema te gustaría comprender hoy? ")

    return tema

# este bloque corresponderia a la conexion con la API de openAI, por falta
# de creditos no es posible, en la parte inf. se simula la consulta

def consultar_api(tema):
    print(f"\nConsultando información sobre: {tema}...")

def recibir_informacion(tema):
    print(f"\nInformación recibida sobre: {tema}")



tema = recibir_tema()

consultar_api(tema)

recibir_informacion(tema)