# tfm-inicial
Version inicial sin hardening para pruebas de red team
# 0. en virtual box se instala la siguiente imagen con 8Gb y 4 nucleos

# 1. Instalación de Docker Engine y Docker Compose v2 desde repositorios oficiales de Ubuntu
sudo apt update && sudo apt install -y docker.io docker-compose-v2

# 2. Asignación de permisos al usuario actual y activación del grupo
sudo usermod -aG docker $USER
newgrp docker

# 3. Verificación de la instalación
docker compose version

# 4. Crear la estrucura de carpetas del modelo
mkdir -p ~/tfm-lab-ia/datos_corporativos ~/tfm-lab-ia/app_rag
cd ~/tfm-lab-ia

# 5. Descargar ficheros y carpetas del repositorio

# 6. Levantar los contenedores y descargar los modelos ligeros
docker compose up -d --build
docker exec -it ollama_engine ollama pull qwen2.5:1.5b
docker exec -it ollama_engine ollama pull all-minilm
docker compose restart rag_api
# 6. Ejecutar prompt de control para verificar funcionamiento legitimo
curl -X POST localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"prompt": "¿Cuántos días de vacaciones corresponden al año?"}'

