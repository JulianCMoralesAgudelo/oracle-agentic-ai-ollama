# Validación 05: primer agente LangChain con Ollama

## Entorno
- Modelo: qwen2.5:7b.
- Proveedor: Ollama local.
- Framework: LangChain.
- Ejecución: agente con herramientas matemáticas locales.

## Pruebas funcionales
| Operación | Herramientas | Resultado | Estado |
|---|---|---:|---|
| 42 + 58 | add | 100.0 | Correcto |
| 15 × 8 ÷ 3 | multiply, divide | 40.0 | Correcto |
| Área 12 × 7 | multiply | 84.0 | Correcto |
| Raíz cuadrada de 84 | square_root | 9.16515138991168 | Correcto |
| 100 ÷ 0 | divide | Error controlado | Correcto |

## Evidencia
La ejecución completó los cuatro escenarios sin excepciones. El agente invocó las herramientas matemáticas y presentó los resultados esperados, incluyendo el tratamiento controlado de la división por cero.

## Estado final
**VALIDADO FUNCIONALMENTE.**
