
from services.bedrock_service import generate_response


def main():

    # Historial inicialmente vacío
    history = []

    # Primera pregunta
    question = "¿Qué es Amazon EC2?"

    print("\nEstudiante:", question)

    answer = generate_response(history, question)

    print("\nCloudMentor AI:", answer)

    # Guardar ambos mensajes en el historial
    history.append({
        "role": "user",
        "content": question
    })

    history.append({
        "role": "assistant",
        "content": answer
    })

    # Segunda pregunta relacionada
    question = (
        "¿Y cómo se diferencia de AWS Lambda?"
    )

    print("\nEstudiante:", question)

    answer = generate_response(history, question)

    print("\nCloudMentor AI:", answer)


if __name__ == "__main__":
    main()
