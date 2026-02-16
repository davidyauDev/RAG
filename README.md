# IA – Ingesta + API (FastAPI + LangChain + Chroma)

Proyecto simple para:
- **Ingestar** documentos de ejemplo en una base vectorial Chroma (carpeta `./db`).
- **Consultar** esos documentos vía una API en FastAPI (`POST /ask`).

## Requisitos
- Python 3.10+ (probado con 3.12)
- Una API key de OpenAI en variable de entorno `OPENAI_API_KEY`

## Instalación (Windows / PowerShell)

1) Crear y activar un entorno virtual:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2) Instalar dependencias:

```powershell
pip install -r requirements.txt
```

3) Configurar variables de entorno

Crea un archivo `.env` en la raíz (junto a `main.py`) con:

```env
OPENAI_API_KEY=tu_api_key_aqui
```

## Uso

### 1) Ingestar documentos (crea/actualiza `./db`)

```powershell
python ingest.py
```

### 2) Levantar la API

```powershell
uvicorn main:app --reload
```

La API queda en:
- http://127.0.0.1:8000
- Swagger: http://127.0.0.1:8000/docs

### 3) Ejemplo de request

```powershell
curl -X POST "http://127.0.0.1:8000/ask" -H "Content-Type: application/json" -d '{"query":"Que es KISAN NEWTON 3?"}'
```

## Notas
- La base vectorial se guarda en la carpeta `db/`. Si la borras, vuelve a correr `python ingest.py`.
- No es recomendable subir `venv/` ni `.env` al repositorio.

## Reinstalar dependencias (otra vez)

En una máquina nueva o después de borrar tu entorno virtual:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
