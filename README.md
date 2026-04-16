# docker-build-flask-app

## Project Description
Docker Flask App project is an effortless Flask application containerized using the Docker.

## Endpoints
- / → Home route
- /status → Application status

## Tools Used 

- Docker 
- Python
- Flask


## How to run

```bash
docker build -t flask-app .
docker run -p 5000:5000 flask-app


