# project-final-backend
Backend del Sistema de Gestión de Proyectos con Análisis Predictivo. Hecho con FastAPI y Python. Usa PostgreSQL, SQLAlchemy y Alembic. Incluye JWT para autenticación y preparación para Machine Learning con Scikit-learn.
# README BACKEND - PredictApp API

## Descripción
PredictApp API es el backend del sistema de gestión de proyectos con enfoque en análisis predictivo. Está desarrollado con FastAPI y organizado de forma modular para facilitar su escalabilidad, mantenimiento e integración con el frontend.

## Tecnologías utilizadas
- Python 3.11+
- FastAPI
- Uvicorn
- Pydantic
- Git y GitHub

## Estructura del proyecto

app/
├── api/
│   └── routes/
│       ├── auth.py
│       └── projects.py
│
├── core/
│   └── config.py
│
├── models/
├── schemas/
├── services/
├── ml/
│
└── main.py

## Cómo ejecutar el proyecto

1. Activar entorno virtual
venv\Scripts\activate

2. Instalar dependencias
pip install -r requirements.txt

3. Ejecutar servidor
python -m uvicorn app.main:app --reload

## Endpoints disponibles

- GET / → Mensaje de bienvenida
- GET /auth → Estado del módulo de autenticación
- GET /projects → Lista de proyectos (datos simulados)
- GET /docs → Documentación automática de FastAPI

## Estado del proyecto (Fase 1)

- Estructura base del backend creada
- API funcional con FastAPI
- Rutas organizadas por módulos
- Entorno de desarrollo configurado
- Preparado para integración con base de datos y frontend

## Autor
Proyecto PredictApp - Desarrollo académico