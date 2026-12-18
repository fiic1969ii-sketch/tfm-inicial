
# tfm-inicial

Versión inicial del laboratorio RAG sin hardening para pruebas de Red Team.

## 0. Requisitos previos (Máquina Virtual)
En VirtualBox (o hipervisor equivalente), instalar la imagen **`ubuntu-24.04.3-live-server-amd64`** con los siguientes recursos mínimos:
* **RAM:** 8 GB
* **CPU:** 4 núcleos

## 1. Instalación de Docker Engine y Docker Compose v2
Ejecutar los siguientes comandos en la terminal de Ubuntu para instalar Docker y asignar permisos al usuario actual:

```bash
sudo apt update && sudo apt install -y docker.io docker-compose-v2 git
sudo usermod -aG docker \$USER
newgrp docker
```

Verificar que la instalación es correcta:

```bash
docker compose version
```

## 2. Descarga del repositorio
Clonar este repositorio directamente en la máquina virtual (esto crea automáticamente la estructura de carpetas `app_rag`, `datos_corporativos` y el fichero `docker-compose.yml`):

```bash
git clone https://github.com
cd tfm-inicial
```
*(Nota: sustituir `TU_USUARIO` por el nombre de usuario de GitHub correspondiente).*

## 3. Despliegue de contenedores y descarga de modelos
Levantar la infraestructura y descargar los modelos ligeros en Ollama:

```bash
docker compose up -d --build
docker exec -it ollama_engine ollama pull qwen2.5:1.5b
docker exec -it ollama_engine ollama pull all-minilm
docker compose restart rag_api
```

## 4. Verificación del entorno
Ejecutar una consulta de control para comprobar que el sistema RAG responde correctamente antes de iniciar las pruebas:

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"prompt": "¿Cuántos días de vacaciones corresponden al año?"}'
```


