# Oracle Agentic AI Foundations con Ollama

Proyecto educativo independiente para reproducir localmente los patrones prácticos de Oracle Agentic AI Foundations utilizando Ollama, LangChain y Model Context Protocol (MCP), sin depender de una API de modelos de pago.

## Objetivo

Documentar y ejecutar laboratorios locales de agentes, herramientas y servidores MCP. Este repositorio es una adaptación educativa; no es un proyecto oficial de Oracle ni sustituye los laboratorios que requieren OCI.

## Stack

- Python 3.12
- Ollama
- Qwen 2.5 7B (modelo recomendado para los ejercicios)
- LangChain y LangGraph
- langchain-ollama
- langchain-mcp-adapters
- MCP Python SDK

## Estructura

```text
oracle-agentic-ai-ollama/
├── labs/
│   ├── langchain/       # Primer agente con herramientas Python
│   ├── mcp/             # Servidor MCP y agente cliente
│   ├── oci/             # Emulación local del agente OCI
│   └── real-world-mcp/  # Agente que consume un servidor MCP independiente
├── docs/                # Guías técnicas y documentación de laboratorios
├── README.md
└── requirements.txt
```

## Requisitos

1. Fedora o una distribución Linux compatible.
2. Python 3.12 y un entorno virtual.
3. Ollama instalado y en ejecución.
4. Modelo `qwen2.5:7b` descargado.

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ollama pull qwen2.5:7b
```

## Laboratorios

- **LangChain:** agente con herramientas matemáticas locales.
- **MCP:** servidor matemático, descubrimiento de herramientas y cliente LangChain.
- **OCI local:** emulación del agente matemático con un loop de herramientas, sin conexión a OCI.
- **Real World MCP:** agente Ollama que descubre y consume herramientas de un servidor MCP independiente.

Consulta los archivos de cada laboratorio para conocer su punto de entrada y ejecución. Los archivos `reference_oci_usage_*.py` son referencias del repositorio original y requieren configuración OCI; no deben ejecutarse como parte de las pruebas locales.

## Documentación

Las cuatro guías técnicas PDF están disponibles en `docs/pdf/`:

- `Lab01_Oracle_Agentic_AI_Foundations_Guia_Tecnica_v2.pdf`
- `Lab02_Oracle_Agentic_AI_Foundations_Guia_Tecnica.pdf`
- `Lab03_Oracle_Agentic_AI_Foundations_Emulacion_Local.pdf`
- `Real_World_MCP_Oracle_Agentic_AI_Foundations_Emulacion_Local.pdf`

Cada guía documenta el laboratorio correspondiente y sus resultados de emulación local.

## Seguridad y alcance

- No almacenar claves, tokens, archivos `.env` ni credenciales en Git.
- No conectar agentes a infraestructura empresarial sin autorización formal.
- Las emulaciones locales no demuestran integración real con OCI.

## Estado

Los laboratorios LangChain, MCP, OCI emulado y Real World MCP cuentan con pruebas locales realizadas. La integración real con OCI Usage API permanece fuera del alcance actual.

## Licencia

Pendiente de definir antes de publicar. Revisar las licencias de los materiales de referencia y dependencias antes de redistribuirlos.
