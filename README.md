# Devops-AgendaTurnos

Portal web  **Agenda Turnos** desplegado con Docker y Nginx en el puerto `8080`, con integración continua en GitHub Actions (`ci-cd.yml`).
Diseño del portal apoyado con: Gemini

## Requisitos previos

* Docker Desktop instalado y en ejecución.
* Acceso a terminal (`cmd`, PowerShell o Bash).

## Despliegue local

1. Levantar el contenedor en segundo plano:
   ```bash
   docker compose -f compose.yaml up -d
   ```

2. Verificar el estado del servicio:
   ```bash
   docker compose -f compose.yaml ps
   ```

3. Acceder al portal en el navegador:
   * Página principal: `http://localhost:8080/`
   * Ruta de verificación: `http://localhost:8080/verificacion.html`

## Monitoreo básico

* **Revisar logs con marcas de tiempo:**
  ```bash
  docker logs --timestamps agendaturnos-web
  ```

* **Ver las últimas 30 líneas del registro:**
  ```bash
  docker logs --tail 30 --timestamps agendaturnos-web
  ```

* **Obtener una medición puntual de recursos:**
  ```bash
  docker stats --no-stream agendaturnos-web
  ```

* **Generar 25 solicitudes de prueba (Windows CMD):**
  ```cmd
  for /L %i in (1,1,25) do @curl -s -o NUL http://localhost:8080/verificacion.html
  ```

## Pipeline CI/CD

El flujo de trabajo `.github/workflows/ci-cd.yml` se ejecuta automáticamente en GitHub Actions ante eventos *push* y *pull request* hacia la rama `main` para validar la integridad del proyecto.
