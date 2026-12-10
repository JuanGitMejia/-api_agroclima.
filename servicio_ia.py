
import os
from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):

    """Consulta a la API de Gemini para obtener una acción correctiva en campo."""

    clave_api = os.environ.get("GEMINI_API_KEY")

    if not clave_api:
        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."

    try:
        cliente_ia = genai.Client(api_key=clave_api)

        prompt = (
            "Actúa como un ingeniero agrónomo especialista en exportación "
            "de arándanos en Lambayeque, Perú.\n\n"

            "DATOS REPORTADOS POR LA CÁMARA FRIGORÍFICA:\n"
            f"Lote: {lote}\n"
            f"Temperatura: {temperatura} °C\n"
            f"Humedad: {humedad} %\n"
            f"Estado de alerta: {estado_alerta}\n\n"

            "REGLAS ESTRICTAS DE PLANTA (NO CUESTIONAR NI MODIFICAR):\n"
            "- Temperatura menor a 4.0 °C: CONGELAMIENTO.\n"
            "- Temperatura entre 4.0 °C y 6.0 °C: ÓPTIMO.\n"
            "- Temperatura mayor a 6.0 °C: DESCOMPOSICIÓN.\n\n"

            "INSTRUCCIONES OBLIGATORIAS:\n"
            "1. Acepta el estado de alerta reportado como válido.\n"
            "2. Respeta estrictamente los rangos de temperatura establecidos.\n"
            "3. No contradigas las reglas de la planta.\n"
            "4. Indica una acción correctiva inmediata para el operario.\n"
            "5. Considera el lote y los datos de temperatura y humedad.\n"
            "6. Redacta exactamente 2 líneas, con lenguaje técnico sencillo.\n"
            "7. No agregues explicaciones, introducciones ni conclusiones.\n\n"

            "OBJETIVO:\n"
            "Indica qué acción debe realizar el operario inmediatamente "
            "para proteger la calidad de los arándanos."
        )

        respuesta = cliente_ia.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return respuesta.text.strip()

    except Exception as error:
        return f"No se pudo conectar con el servicio de IA: {str(error)}"


