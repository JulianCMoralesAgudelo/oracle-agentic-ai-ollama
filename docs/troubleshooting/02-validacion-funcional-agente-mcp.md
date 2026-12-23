# Validación funcional 02: agente LangChain + Ollama + MCP

## Objetivo
Validar que el agente descubre e invoca herramientas publicadas por un servidor MCP.

## Ejecución
`python labs/mcp/first_agent_with_mcp_ollama.py`

## Resultado
Ejecución completada correctamente. El agente descubrió cuatro herramientas: add, multiply, divide y square_root.

## Casos de prueba

| Caso | Operación | Resultado | Estado |
|---|---|---:|---|
| 1 | 42 + 58 | 100.0 | Exitoso |
| 2 | (15 × 8) ÷ 3 | 40.0 | Exitoso |
| 3 | Área de rectángulo 12 × 7 | 84.0 | Exitoso |
| 4 | Raíz cuadrada de 84 | 9.16515138991168 | Exitoso |
| 5 | 100 ÷ 0 | Error controlado: Cannot divide by zero | Exitoso |

## Observaciones técnicas
- El agente descubrió las herramientas disponibles mediante MCP.
- Las operaciones se ejecutaron mediante llamadas al servidor MCP.
- Se comprobó una secuencia de llamadas: multiplicación seguida de división.
- Se comprobó otra secuencia: cálculo del área seguido de raíz cuadrada.
- La división por cero produjo un error controlado y el agente explicó que la operación no está definida.

## Concepto clave
MCP permite desacoplar las herramientas del agente. El servidor publica las capacidades y diferentes aplicaciones de IA pueden descubrirlas y utilizarlas mediante el protocolo.

## Conclusión
La demostración funcional del Lab 02 finalizó correctamente con los cinco casos de prueba.

## Estado
VALIDADO.
