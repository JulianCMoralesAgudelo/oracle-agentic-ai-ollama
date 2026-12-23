# Validación 04: agente Real-World MCP con Ollama

## Entorno
- Modelo: qwen2.5:7b.
- Proveedor LLM: Ollama local.
- Orquestación: LangChain create_agent().
- Transporte MCP: stdio.
- Servidor: labs/mcp/mcp_math_server.py.

## Descubrimiento
El cliente descubrió correctamente cuatro herramientas: add, multiply, divide y square_root.

## Pruebas funcionales
| Operación | Herramientas | Resultado | Estado |
|---|---|---:|---|
| 42 + 58 | add | 100.0 | Correcto |
| 15 × 8 ÷ 3 | multiply, divide | 40.0 | Correcto |
| Área 12 × 7 | multiply | 84.0 | Correcto |
| Raíz cuadrada de 84 | square_root | 9.16515138991168 | Correcto |
| 100 ÷ 0 | divide | Error controlado | Correcto |

## Observación: llamadas paralelas
En la prueba (15 × 8) ÷ 3, Qwen generó llamadas a multiply(15, 8) y divide(120, 3) en una misma respuesta. El servidor MCP ejecutó ambas y devolvió 120.0 y 40.0, respectivamente.

El resultado fue correcto, pero esta ejecución no demuestra que el modelo garantice la secuencialidad. En operaciones con dependencias o efectos secundarios, el orden debe controlarse explícitamente.

## Estado final
**VALIDADO FUNCIONALMENTE CON LIMITACIÓN DOCUMENTADA.**
