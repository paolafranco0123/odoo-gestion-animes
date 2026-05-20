# Gestion de Animes - Modulo Odoo 16

Modulo personalizado de Odoo 16 para gestionar listas de anime.
Desarrollado como proyecto de 2 DAW - IES Almunia 2024/2025.

## Requisitos
- Docker Desktop
- Docker Compose v2

## Instalacion
`ash
git clone https://github.com/paolafranco0123/odoo-gestion-animes.git
cd odoo-gestion-animes
docker compose up -d
`ash

Accede a http://localhost:8069 y crea una base de datos.
Ve a Aplicaciones, actualiza la lista e instala Gestion de Animes.

## Funcionalidades
- Registro de animes con titulo, genero, estado y puntuacion
- Campo calculado de progreso en porcentaje
- Completado automatico al llegar al 100pct de episodios
- Validaciones: puntuacion 1-10, titulo minimo 2 caracteres
- Campos saga, prioridad y fecha de emision
