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

## Monitoring Stack

This project includes a monitoring system using:

- Prometheus → metrics collection
- Grafana → visualization dashboards
- Blackbox Exporter → endpoint monitoring

### Running Containers

- Flask App → port 5000  
- Prometheus → port 9090  
- Grafana → port 3000  
- Blackbox → port 9115  

### Run Project

```bash
docker-compose up -d

