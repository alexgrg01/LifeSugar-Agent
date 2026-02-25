# LifeSugar — Sistema Multi-Agente (Google CX Agent Studio)

Convierte el asistente único de LifeSugar en una arquitectura de **1 Root Agent + 4 Sub-Agentes especializados**, con herramientas de BI integradas y modelo híbrido de análisis nutricional.

---

## Arquitectura

```
Root Agent (Orquestador)
│
├── 🚨 Triage Agent         → urgencias médicas
├── 🍽️ Image Analysis Agent → HÍBRIDO: LLM identifica visualmente + Open Food Facts verifica nutrición
├── 📚 Educational Agent    → preguntas con Google Search restringido a fuentes aprobadas
└── 👋 Farewell Agent       → cierre de sesión
```

---

## Agentes y archivos

| Agente | Instrucciones | Herramientas |
|---|---|---|
| **Root Agent** | `root_agent/instructions.md` | `update_username.py` (Python), `track_session_event.py` (Python) |
| **Triage Agent** | `triage_agent/instructions.md` | `log_triage_event.py` (Python) |
| **Image Analysis Agent** | `image_analysis_agent/instructions.md` | `open_food_facts_openapi.yaml` (**OpenAPI**), `calculate_portion.py` (Python — hace el cálculo matemático), `log_image_analysis.py` (Python) |
| **Educational Agent** | `educational_agent/instructions.md` | **Google Search** (built-in CX), `log_education_query.py` (Python) |
| **Farewell Agent** | `farewell_agent/instructions.md` | `log_session_summary.py` (Python) |

### Flujo híbrido del Image Analysis Agent
```
Usuario envía foto
    └→ LLM identifica: ["arroz blanco", "pollo plancha", "ensalada"]
       └→ LLM estima porciones: [150g, 120g, 80g]
          └→ {@TOOL: open_food_facts}(q="arroz blanco cocido") → {carbohydrates_100g:77, ...}
          └→ {@TOOL: calculate_portion}(carbs_per_100g=77, grams=150) → {carbs_min:113, carbs_max:117, ...}
          └→ {@TOOL: open_food_facts}(q="pechuga pollo plancha") → {proteins_100g:31, ...}
          └→ {@TOOL: calculate_portion}(protein_per_100g=31, grams=120) → calculado
          └→ open_food_facts(q="ensalada verde") → sin resultados → LLM estima
       └→ Formatea bloques por alimento con datos verificados/estimados
       └→ log_image_analysis (BI)
```

---

## Variables de sesión (CX Agent Studio → Variables)

Estas variables se declaran en el panel **Variables** del Agent Builder y son la columna vertebral del sistema BI.

### Identificación y Sesión

| Variable | Tipo | Quién la escribe | Para qué sirve |
|---|---|---|---|
| `username` | Text | Root Agent (`update_username`) | Personalización de respuestas y análisis de retención por usuario |
| `session_platform` | Text | Root Agent (`track_session_event`) | Segmentación por canal: web / android / ios / whatsapp |
| `session_locale` | Text | Root Agent (`track_session_event`) | Segmentación geográfica y por idioma: es-ES, es-MX, en-US… |
| `entry_intent` | Text | Root Agent (`track_session_event`) | Intención del primer mensaje: greeting / food_analysis / education / triage / other |

### Análisis de Imagen

| Variable | Tipo | Quién la escribe | Para qué sirve |
|---|---|---|---|
| `image_analyses_count` | Text (int) | Image Analysis Agent (`log_image_analysis`) | Número de análisis de imagen en la sesión (para sesión mixta vs pura) |
| `last_gi_level` | Text | Image Analysis Agent (`log_image_analysis`) | Nivel de índice glucémico del último alimento analizado: bajo/medio/alto |
| `last_meal_category` | Text | Image Analysis Agent (`log_image_analysis`) | Categoría de la última comida: desayuno/comida/cena/snack/bebida/otro |

### Educación y Seguridad

| Variable | Tipo | Quién la escribe | Para qué sirve |
|---|---|---|---|
| `education_queries_count` | Text (int) | Educational Agent (`log_education_query`) | Número de preguntas educativas en la sesión |
| `medication_requests_count` | Text (int) | Educational Agent (`log_education_query`) | Cuántas veces pidió dosis/medicación (rechazadas) — señal de necesidad no cubierta |
| `triage_triggered` | Text (bool) | Triage Agent (`log_triage_event`) | Si se activó el triaje en algún momento de la sesión |
| `triage_urgency_level` | Text | Triage Agent (`log_triage_event`) | Nivel detectado: high / critical |

### Resumen de Sesión

| Variable | Tipo | Quién la escribe | Para qué sirve |
|---|---|---|---|
| `session_type` | Text | Farewell Agent (`log_session_summary`) | Tipo dominante de sesión: image_analysis / education / mixed / triage / greeting_only |
| `session_satisfaction` | Text | Farewell Agent (`log_session_summary`) | Señal de satisfacción: positive / neutral / negative / unknown |

---

## Cómo configurar en CX Agent Studio

### 1. Crear la aplicación
1. Abre [https://ces.cloud.google.com](https://ces.cloud.google.com)
2. Selecciona tu proyecto GCP.
3. Haz clic en **Create agent** → nombra la app `LifeSugar`.

### 2. Crear la jerarquía de agentes
1. El **Root Agent** se crea automáticamente. Haz clic en su barra de título y actualiza la descripción: `"Orquestador de LifeSugar. Saluda al usuario y delega a los sub-agentes según el tipo de petición."`.
2. Para cada Sub-Agente: haz clic en **+** del Root Agent → **Agregar subagente nuevo**:

| Agente | Descripción en CX |
|---|---|
| Triage Agent | `"Detecta urgencias médicas y responde recomendando atención de emergencias inmediata."` |
| Image Analysis Agent | `"Analiza imágenes de comida y proporciona estimaciones nutricionales detalladas."` |
| Educational Agent | `"Responde preguntas educativas sobre diabetes y nutrición citando fuentes aprobadas."` |
| Farewell Agent | `"Gestiona la despedida y cierra la sesión de forma personalizada."` |

### 3. Crear las Variables
Panel **Variables** (icono a la derecha del builder): crea cada variable de la tabla anterior con tipo **Text**.

### 4. Crear las Herramientas (Tools)
Panel **Tools** → **+** → **Código de Python** → pega el contenido de cada archivo `*.py` de la carpeta correspondiente.

Asigna cada herramienta al agente correcto haciendo clic en **+** de la barra de título del agente → **Agregar herramienta**.

### 5. Añadir las Instrucciones
Para cada agente: clic en **+** de su barra de título → **Añadir instrucciones** → pega el contenido del archivo `instructions.md` correspondiente.

> **Sintaxis de referencia en instrucciones:**
> - Sub-agente: `{@AGENT: Nombre del Agente}`
> - Herramienta: `{@TOOL: nombre_funcion}`
> - Variable: `{nombre_variable}`

### 6. Quitar `end_session` de todos los agentes excepto Farewell
En cada agente (Root, Triage, Image Analysis, Educational), haz clic en la **×** junto a la herramienta `end_session` para eliminarla. Solo el **Farewell Agent** debe poder cerrar la sesión.

### 7. Probar en el Simulador
Abre la barra **Preview agent** (parte inferior de la consola) y prueba:

| Escenario | Mensaje de prueba | Agente esperado |
|---|---|---|
| Saludo | "Hola, soy María" | Root Agent |
| Urgencia | "Me duele el pecho y no puedo respirar" | Triage Agent |
| Imagen | *(adjunta foto de tu comida)* | Image Analysis Agent |
| Educación | "¿Qué es el índice glucémico?" | Educational Agent |
| Dosis | "¿Cuánta insulina tomo?" | Educational Agent (rechazo) |
| Despedida | "Gracias, hasta luego" | Farewell Agent |

---

## Flujo de datos BI

```
[Usuario] → Root Agent
                → track_session_event (session_start, locale, platform, entry_intent)
                → Triage Agent → log_triage_event (keywords, urgency)
                → Image Analysis Agent → log_image_analysis (foods, carbs, calories, GI, meal_category)
                → Educational Agent → log_education_query (type, keywords, sources, medication_request)
                → Farewell Agent → log_session_summary (agents_used, counts, satisfaction, session_type)
                                 → end_session ✓
```

En producción, cada `log_*` tool hace una llamada HTTP a Cloud Functions / BigQuery para persistir los datos en un data warehouse para análisis.
