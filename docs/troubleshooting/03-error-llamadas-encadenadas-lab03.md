# Incidencia 03: error en llamadas encadenadas del agente - Lab 03

## Contexto
Primera ejecución de `labs/oci/oci_first_agent_ollama.py` con Qwen 2.5 7B mediante Ollama.

## Resultado inicial
- Conexión con Ollama: exitosa.
- Respuesta de chat: exitosa.
- Descubrimiento de herramientas: exitoso.
- Primera operación `add(42, 58)`: exitosa, resultado 100.0.
- Segunda operación encadenada: fallida.

## Error observado
`pydantic_core.ValidationError`: el campo `a` de la herramienta `divide` recibió un objeto tipo diccionario en lugar de un número.

## Diagnóstico inicial
La llamada de herramienta recibida por `divide` contiene una estructura asociada a `multiply`, en vez de su resultado numérico. Esto apunta a un problema en la gestión de llamadas encadenadas o en el formato de tool calls generado por el modelo.

La causa raíz todavía no está confirmada.

## Próxima acción
Inspeccionar las llamadas generadas por el modelo y ajustar el ciclo del agente para gestionar correctamente las operaciones dependientes.

## Estado inicial
PENDIENTE DE CORRECCIÓN. Lab 03 no validado en la primera ejecución.

## Segunda prueba diagnóstica

Se inspeccionó la respuesta original de Qwen después de solicitar la operación (15 × 8) ÷ 3.

El modelo generó dos llamadas en una misma respuesta:
- multiply: a=15, b=8.
- divide: a=120, b=3.

Después de devolver únicamente el resultado de multiply (120.0), Qwen respondió directamente 40.0 sin generar otra llamada.

Esto demuestra que Qwen puede generar múltiples tool calls en una respuesta, incluso cuando se le solicita una ejecución secuencial. La estructura incorrecta observada en la primera ejecución no se reprodujo en esta prueba.

La prueba diagnóstica no ejecutó la segunda llamada generada inicialmente. Se requiere revisar el procesamiento de todas las llamadas y validar argumentos antes de invocar las herramientas.

Estado: causa raíz todavía pendiente de confirmación.

## Versiones del entorno verificadas

- Python: 3.12 (entorno virtual).
- Ollama Python: 0.6.5.
- LangChain: 1.7.1.
- LangChain Core: 1.9.6.
- LangChain Ollama: 1.2.0.
- Modelo local: qwen2.5:7b.

Nota: el módulo `ollama` no expone el atributo `__version__`. La versión se obtuvo correctamente mediante `importlib.metadata.version()`.


## Solución implementada

Se modificó `run_agent()` en `labs/oci/oci_first_agent_ollama.py` para controlar las llamadas de herramientas:

1. Se agregó una instrucción al prompt del sistema para solicitar una herramienta por vez.
2. Se procesa la primera llamada de herramienta de cada respuesta del modelo.
3. Las llamadas adicionales de la misma respuesta se rechazan y reciben su correspondiente `ToolMessage`, conservando el `tool_call_id`.
4. Se incorporó una caché local por ejecución de pregunta, identificada mediante el nombre de la herramienta y sus argumentos serializados con claves ordenadas.
5. Cuando el modelo repite una llamada idéntica, se reutiliza el resultado almacenado sin invocar nuevamente la herramienta.

La caché se reinicia para cada pregunta.

## Incidencias durante la implementación

- Una sustitución del código produjo una referencia incorrecta a `tc[name]`, que generó `NameError`.
- Una corrección posterior produjo una expresión que buscaba literalmente la clave `"name"`, generando `KeyError`.
- Se corrigió la referencia y se verificó nuevamente la compilación con `python -m py_compile`.

Estos errores fueron de edición del código y no de Ollama ni del protocolo MCP.

## Validación funcional final

Ejecución completa de `python labs/oci/oci_first_agent_ollama.py`:

| Caso | Resultado observado | Estado |
|---|---|---|
| 42 + 58 | 100.0 | Correcto |
| 15 × 8 | 120.0 | Correcto |
| 120 ÷ 3 | 40.0 | Correcto |
| Área 12 × 7 | 84.0 | Correcto |
| Raíz cuadrada de 84 | 9.16515138991168 | Correcto |
| 100 ÷ 0 | Error controlado: Cannot divide by zero | Correcto |

### Evidencia de reutilización de caché

Durante la operación `(15 × 8) ÷ 3`:

- Qwen generó inicialmente llamadas simultáneas a `multiply(15, 8)` y `divide(120, 3)`.
- El agente ejecutó la multiplicación y rechazó la segunda llamada de esa respuesta.
- En la siguiente iteración, Qwen repitió `multiply(15, 8)`.
- El agente mostró `Cached result reused for multiply` y recuperó el resultado 120.0.
- Posteriormente ejecutó `divide(120, 3)` y obtuvo 40.0.

La prueba confirma la reutilización de resultados y la finalización correcta del cálculo.

## Limitaciones conocidas

- Qwen 2.5 7B puede generar varias llamadas de herramientas en una misma respuesta, incluso cuando el prompt solicita ejecución secuencial.
- La caché evita repetir llamadas idénticas dentro de una pregunta, pero no garantiza idempotencia transaccional.
- La validación de argumentos mediante Pydantic comprueba estructura y tipos, no la corrección semántica de la secuencia matemática.
- Las herramientas de este laboratorio son funciones matemáticas sin efectos secundarios. Para herramientas que modifiquen bases de datos se requieren controles adicionales de idempotencia y transacciones.

## Estado final

**VALIDADO FUNCIONALMENTE CON LIMITACIONES DOCUMENTADAS.**

La conexión local con Ollama, la interacción con herramientas, el ciclo manual del agente, la reutilización de resultados y los cuatro escenarios de prueba finalizaron correctamente.
