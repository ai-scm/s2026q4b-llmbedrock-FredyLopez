# CloudMentor AI

**Asistente conversacional para el aprendizaje de AWS Cloud Practitioner, impulsado por Amazon Bedrock y Amazon Nova Lite.**

## 1. Descripción del proyecto

CloudMentor AI es una aplicación web conversacional diseñada para apoyar el aprendizaje de los fundamentos de computación en la nube y los servicios de Amazon Web Services (AWS), tomando como referencia los contenidos de la certificación **AWS Certified Cloud Practitioner**.

La aplicación utiliza un modelo de inteligencia artificial generativa desplegado a través de Amazon Bedrock para ofrecer explicaciones, resolver dudas y facilitar el estudio mediante una interacción conversacional. Su propósito es proporcionar una experiencia de aprendizaje accesible, en español y orientada a la comprensión de conceptos, no solamente a la consulta de información.

Desde una perspectiva de negocio, CloudMentor AI demuestra cómo los modelos fundacionales pueden integrarse en aplicaciones reales para ofrecer acompañamiento educativo, reducir las barreras de acceso al conocimiento técnico y facilitar procesos de capacitación. La solución también constituye una base extensible para desarrollar asistentes especializados en otros dominios empresariales.

## 2. Funcionalidades principales

- **Asistente conversacional:** permite realizar preguntas sobre AWS y recibir respuestas contextualizadas.
- **Explicaciones educativas:** presenta conceptos técnicos de forma clara, progresiva y adaptada al aprendizaje.
- **Contexto de conversación:** conserva el historial de la sesión para que el asistente pueda comprender preguntas relacionadas con intercambios anteriores.
- **Preparación para AWS Cloud Practitioner:** aborda temas como infraestructura global, servicios de cómputo, almacenamiento, bases de datos, redes, seguridad, costos y arquitectura.
- **Interfaz web interactiva:** desarrollada con Streamlit, con historial de mensajes y preguntas sugeridas.
- **Contenerización:** permite ejecutar la aplicación mediante Docker, facilitando su despliegue en otros entornos.

## 3. Arquitectura de la solución

La aplicación utiliza una arquitectura sencilla por componentes, separando la interfaz de usuario, la configuración, las instrucciones del asistente y la comunicación con el servicio de inteligencia artificial.

### Flujo general

![Diagrama](llmbedrock.drawio.png)

1. El usuario escribe una pregunta desde la interfaz de Streamlit.
2. La aplicación recupera el historial de conversación almacenado en la sesión.
3. El servicio de Bedrock prepara los mensajes y las instrucciones del sistema.
4. La solicitud se envía a Amazon Bedrock mediante la API Converse de Boto3.
5. Amazon Nova Lite procesa la solicitud y genera una respuesta.
6. La respuesta se presenta en la interfaz y se incorpora al historial de la sesión.

### Tecnologías utilizadas

| Tecnología       | Propósito                                     |
| ---------------- | --------------------------------------------- |
| Python           | Lenguaje principal                            |
| Streamlit        | Interfaz web conversacional                   |
| Amazon Bedrock   | Acceso a modelos fundacionales                |
| Amazon Nova Lite | Modelo de inteligencia artificial utilizado   |
| Boto3            | SDK de Python para interactuar con AWS        |
| Converse API     | Interfaz de comunicación con el modelo        |
| python-dotenv    | Carga de variables de entorno                 |
| Docker           | Contenerización de la aplicación              |
| Git / GitHub     | Control de versiones y alojamiento del código |

## 4. Estructura del proyecto

```text
s2026q4b-llmbedrock-FredyLopez/
│
├── app.py
├── test_bedrock.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── .env
│
├── config/
│   └── settings.py
│
├── prompts/
│   └── system_prompt.py
│
└── services/
    └── bedrock_service.py
```

Descripción de los componentes:

- `app.py`: contiene la interfaz web desarrollada con Streamlit y administra el historial de conversación.
- `test_bedrock.py`: permite comprobar la comunicación con Amazon Bedrock y verificar el funcionamiento del contexto conversacional.
- `config/settings.py`: centraliza la configuración del proyecto y la lectura de variables de entorno.
- `prompts/system_prompt.py`: define el comportamiento, el rol y las instrucciones educativas del asistente.
- `services/bedrock_service.py`: implementa la integración con Amazon Bedrock mediante Boto3 y la API Converse.
- `requirements.txt`: contiene las dependencias de Python.
- `Dockerfile`: define la imagen necesaria para ejecutar la aplicación en Docker.
- `.dockerignore`: excluye archivos innecesarios del contexto de construcción de Docker.
- `.env`: contiene la configuración y las credenciales temporales necesarias para conectarse con AWS. Este archivo no debe incluirse en el repositorio.

## 5. Requisitos previos

Para ejecutar el proyecto se necesita:

- Python 3.12 o superior compatible con las dependencias del proyecto.
- Una cuenta de AWS con acceso autorizado a Amazon Bedrock.
- Acceso al modelo Amazon Nova Lite en la región seleccionada.
- Una clave temporal de API de Amazon Bedrock.
- Docker instalado (para la ejecución contenerizada).

**Configuración utilizada en este laboratorio:**

| Parámetro               | Valor            |
| ----------------------- | ---------------- |
| Proveedor de IA         | Amazon Bedrock   |
| Modelo                  | Amazon Nova Lite |
| Región AWS              | `us-east-1`      |
| SDK                     | Boto3            |
| API                     | Converse         |
| Interfaz                | Streamlit        |
| Puerto de la aplicación | `8501`           |

## 6. Configuración de AWS Bedrock

### 6.1. Habilitar el acceso al modelo

Desde la consola de AWS:

1. Ingresar a Amazon Bedrock.
2. Seleccionar la región `us-east-1`.
3. Verificar que Amazon Nova Lite esté disponible y autorizado para utilizarse.
4. Generar una clave temporal de API de Amazon Bedrock desde la opción correspondiente de la consola.

En este laboratorio se utiliza una clave temporal mediante la variable `AWS_BEARER_TOKEN_BEDROCK`, en lugar de configurar credenciales AWS tradicionales.

### 6.2. Configurar las variables de entorno

Crear un archivo `.env` en la raíz del proyecto:

```bash
cp .env.example .env
```

Los valores de `MAX_TOKENS` y `TEMPERATURE` pueden ajustarse para modificar el comportamiento de generación del modelo.

## 7. Ejecución local

### 7.1. Clonar el repositorio

```bash
git clone https://github.com/ai-scm/s2026q4b-llmbedrock-FredyLopez
cd s2026q4b-llmbedrock-FredyLopez
```

### 7.2. Crear un entorno virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 7.3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 7.4. Configurar las variables de entorno

Crear el archivo `.env` siguiendo las instrucciones de la sección anterior.

### 7.5. Ejecutar una prueba de conexión

```bash
python test_bedrock.py
```

Esta prueba permite verificar la comunicación con Amazon Bedrock y comprobar que el asistente puede mantener el contexto entre preguntas relacionadas.

### 7.6. Iniciar la aplicación

```bash
streamlit run app.py
```

La aplicación estará disponible en:

```text
http://localhost:8501
```

## 8. Ejecución mediante Docker

El proyecto incluye un `Dockerfile` para construir una imagen independiente de la aplicación y ejecutarla en un contenedor.

### 8.1. Construir la imagen

Desde la raíz del repositorio:

```bash
docker build -t cloudmentor-ai:1.0 .
```

### 8.2. Ejecutar el contenedor

```bash
docker run -d \
  --name cloudmentor-ai \
  --env-file .env \
  -p 8501:8501 \
  cloudmentor-ai:1.0
```

La opción `--env-file .env` permite inyectar las variables de entorno en tiempo de ejecución, sin incorporar las credenciales dentro de la imagen.

### 8.3. Verificar el contenedor

Consultar los contenedores activos:

```bash
docker ps
```

Consultar los registros de ejecución:

```bash
docker logs cloudmentor-ai
```

Acceder a la aplicación:

```text
http://localhost:8501
```

### 8.4. Administrar el contenedor

Detener:

```bash
docker stop cloudmentor-ai
```

Iniciar nuevamente:

```bash
docker start cloudmentor-ai
```

Eliminar:

```bash
docker rm -f cloudmentor-ai
```

## 9. Seguridad y consideraciones

- El archivo `.env` contiene credenciales y no debe subirse al repositorio.
- Las credenciales temporales de Bedrock tienen una vigencia limitada y deben renovarse cuando expiren.
- La imagen Docker no incluye el archivo `.env`; las variables se proporcionan al iniciar el contenedor.
- El historial de conversación se conserva en el estado de sesión de Streamlit. No se implementa persistencia en una base de datos.
- El acceso al modelo depende de los permisos, las políticas y la disponibilidad configurados en la cuenta AWS.
- La aplicación requiere conexión con Amazon Bedrock para generar respuestas.

## 10. Resultado

CloudMentor AI integra una interfaz conversacional, un modelo fundacional de Amazon Bedrock y una arquitectura contenerizada para demostrar una aplicación práctica de inteligencia artificial generativa sobre AWS.

El resultado es un asistente educativo funcional que permite explorar cómo los servicios administrados de AWS pueden utilizarse para construir soluciones basadas en modelos fundacionales, manteniendo separados los componentes de interfaz, configuración e integración con el proveedor de IA.
