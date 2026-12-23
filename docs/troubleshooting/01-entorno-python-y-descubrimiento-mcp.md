# Incidencia 01: entorno Python y descubrimiento MCP

## Contexto
Validación del Lab 02 desde la raíz del repositorio.

## Problema observado
`ModuleNotFoundError: No module named langchain_mcp_adapters`.

## Causa raíz
Se ejecutó Python sin activar el entorno virtual que contiene las dependencias.

## Solución aplicada
Activar `~/venvs/oracle-agentic-ai` mediante `source ~/venvs/oracle-agentic-ai/bin/activate` antes de ejecutar los laboratorios.

## Evidencia de validación
La ejecución posterior de `python labs/mcp/test_mcp_discovery.py` descubrió correctamente cuatro herramientas: add, multiply, divide y square_root.

## Lección operativa
Activar el entorno virtual antes de ejecutar los scripts y registrar las incidencias con su causa, solución y evidencia.

## Estado
Prueba de descubrimiento MCP exitosa. Cuatro herramientas detectadas.
