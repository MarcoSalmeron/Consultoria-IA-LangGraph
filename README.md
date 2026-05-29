🏢 Proyecto: Agencia de Consultoría IA Autónoma
(Multi-Agente Jerárquico)
El objetivo: Crear un sistema multi-agente que funcione como un equipo especializado gestionado por un Agente Supervisor. El sistema será capaz de procesar solicitudes complejas como:

"Investiga el mercado de vehículos eléctricos en México, analiza los precios, genera una gráfica de barras y entrégame un reporte en PDF".

¿Por qué es un gran reto y qué aprenderás?
🧠 Enrutamiento por Supervisor
En lugar de un flujo lineal simple, aprenderás a construir un nodo Supervisor impulsado por LLM. Este nodo analiza la entrada del usuario y decide dinámicamente a qué sub-agente delegar la tarea:

Investigador: Búsqueda y extracción de datos.

Analista de Datos: Procesamiento y generación de visualizaciones.

Redactor: Consolidación de la información en formatos finales.

✋ Human-in-the-Loop (HIL) Nativo
Implementaremos las interrupciones nativas de LangGraph. El grafo pausará su ejecución automáticamente antes de realizar acciones críticas (como ejecutar código Python o enviar correos), solicitando tu aprobación explícita desde la interfaz antes de continuar.