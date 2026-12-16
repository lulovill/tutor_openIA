# Tutor de aprendizaje con API de OpenAI

## Descripción

Este proyecto consiste en un tutor educativo desarrollado en Python que utiliza la API de OpenAI para ofrecer explicaciones sobre diferentes temas.

El objetivo es proporcionar una introducción general al tema seleccionado y permitir que el usuario continúe aprendiendo mediante preguntas dentro de una misma conversación, conservando el contexto.

## Estructura del proyecto

- `app.py`: punto de entrada y ejecución de la aplicación.
- `funcionesapp.py`: contiene las funciones encargadas de la comunicación con OpenAI y la gestión de la conversación.
- `appsim.py`: versión simulada que representa el flujo de consulta y recepción de información sin realizar conexiones externas.
- `.env`: archivo destinado a almacenar la API Key.
- `.env.example`: ejemplo de configuración de la variable de entorno.
- `requirements.txt`: dependencias necesarias para ejecutar el proyecto.

## Requisitos

- Python 3.10 o superior.
- Una API Key de OpenAI para ejecutar la versión real.
- Dependencias especificadas en `requirements.txt`.

## Instalación

1. Crear y activar un entorno virtual.
2. Instalar las dependencias:

```bash
pip install -r requirements.txt
```

3. Configurar la API Key en el archivo `.env`:

```env
OPENAI_API_KEY=tu_api_key
```

## Ejecución

**Versión real:**

```bash
python app.py
```

Esta versión se conecta a la API de OpenAI, genera una explicación inicial y permite continuar la conversación mediante preguntas.

**Versión simulada:**

```bash
python appsim.py
```

Esta versión permite observar el flujo básico del programa sin utilizar la API ni consumir créditos. No genera respuestas educativas mediante inteligencia artificial.

## Consideraciones sobre las pruebas

Durante el desarrollo no fue posible realizar una comprobación completa de la conexión con la API debido a la falta de créditos disponibles en la cuenta de OpenAI utilizada.

Por este motivo, la versión real queda preparada para su ejecución, pero no se pudo verificar su funcionamiento de extremo a extremo.

Para realizar una comprobación, se puede ingresar una API Key propia con saldo disponible en el archivo `.env` y ejecutar `app.py`.

La API Key debe mantenerse privada y no debe compartirse ni subirse al repositorio.

## Organización del código

El proyecto utiliza una separación básica de responsabilidades entre el archivo de ejecución y el módulo que contiene las funciones principales. Esto facilita el mantenimiento y permite realizar modificaciones sin concentrar toda la lógica en un único archivo.
