DOCUMENTACIÓN DEL PROYECTO  
Fausto Hidrobo  


1. Introducción

El proyecto siguiente tiene como objetivo aplicar las algunas funcionalidades de Git y GitHub para aplicarlo en proyectos de Ciencias de datos. Empezamos creando un repositorio llamado "procesamiento-ciencias de datos", además se creo y configuró un archivo .gitignore, se elaboró un archivo README.md y se implementó un archivo en Python llamado preprocesamiento.py.

También se solicitó unas ramas de desarrollo mediante una rama llamada "feature-preprocesamiento", se realizó un commit con los cambios implementados, se subieron los archivos al repositorio remoto en GitHub y se creó una Pull Request para fusionar los cambios con la rama principal "main".

Este proceso permite comprender cómo se organiza un proyecto de Ciencia de Datos usando control de versiones, buenas prácticas de documentación y automatización básica mediante GitHub Actions.


 2. Objetivo del proyecto

Aplicar de manera práctica el uso de Git y GitHub para la gestión de versiones y la colaboración en proyectos de Ciencia de Datos. Además, implementar un preprocesamiento completo de datasets usando Pandas, incluyendo la gestión de valores nulos, normalización, codificación de variables categóricas y eliminación de duplicados.


3. Funcionalidades implementadas

Durante el desarrollo de la práctica se utilizaron diversos comandos de Git para gestionar el control de versiones del proyecto y mantener sincronizado el repositorio local con GitHub.
Comando	Descripción	Propósito
git init	Inicializa un repositorio Git local.	Permitir el control de versiones dentro del proyecto.
git clone URL	Clona un repositorio remoto desde GitHub.	Obtener una copia local del repositorio creado.
git status	Muestra el estado actual de los archivos.	Verificar archivos modificados, agregados o pendientes de commit.
git add .	Agrega archivos al área de preparación (staging).	Preparar los cambios antes de realizar un commit.
git commit -m "mensaje"	Guarda un punto de control con descripción.	Registrar cambios realizados en el proyecto.
git branch	Lista las ramas existentes.	Verificar la estructura de ramas del proyecto.
git checkout -b feature-preprocesamiento	Crea y cambia a una nueva rama.	Implementar nuevas funcionalidades sin afectar la rama principal.
git push	Envía cambios al repositorio remoto.	Actualizar el repositorio en GitHub.
git pull	Descarga y sincroniza cambios remotos.	Mantener actualizado el repositorio local.
git merge	Fusiona ramas del proyecto.	Integrar nuevas funcionalidades a la rama principal.
git branch -d feature-preprocesamiento	Elimina una rama local.	Limpiar ramas que ya fueron fusionadas.

Automatización: explicación del workflow de GitHub Actions creado
Se implementó un workflow básico utilizando GitHub Actions con el objetivo de automatizar procesos de validación dentro del repositorio. GitHub Actions permite ejecutar tareas automáticas cada vez que ocurre un evento en el proyecto, como un push o la creación de una pull request.
El workflow configurado tuvo como finalidad verificar automáticamente la correcta integración del código en el repositorio, facilitando la automatización de tareas repetitivas y fortaleciendo las prácticas DevOps dentro del desarrollo del proyecto.
El archivo de configuración del workflow se ubica en:
.github/workflows/
Entre las funciones principales del workflow implementado se encuentran:
•	Ejecución automática al realizar un push al repositorio.
•	Verificación de cambios integrados en ramas del proyecto.
•	Automatización del proceso de integración continua.
•	Apoyo en la detección temprana de errores durante el desarrollo.

La utilización de GitHub Actions permitió mejorar la organización del proyecto y establecer un flujo de trabajo más eficiente y automatizado dentro del entorno colaborativo de Git y GitHub.

