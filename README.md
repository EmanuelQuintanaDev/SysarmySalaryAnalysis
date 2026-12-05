# Sysarmy Salary Analysis

Proyecto personal de Ingeniería de Software, Ingeniería de Datos y Ciencia de Datos aplicado a las encuestas salariales del sector IT argentino realizadas por Sysarmy.

## Objetivo

Analizar la evolución de los salarios nominales y reales, estudiar variables asociadas a las remuneraciones, identificar patrones y evaluar modelos estadísticos y predictivos. La implementación original quedó incompleta; actualmente se retoma como ejercicio de auditoría técnica y evolución controlada del software asistida por IA.

## Estado actual

- Carga y limpieza inicial de datos implementadas parcialmente.
- Auditoría de arquitectura, contratos, tratamiento de errores y calidad de datos en curso.
- Pruebas automatizadas, análisis exploratorio reproducible y modelado estadístico/predictivo pendientes de desarrollo y validación.

Los resultados y reglas de transformación del código antiguo todavía no han sido validados. No interpretar el dataset procesado como una referencia salarial definitiva.

## Estructura

- `source/`: código Python original de carga y limpieza.
- `notebooks/`: experimentación y procesamiento; sin resultados de ejecución almacenados.
- `data/raw/`: archivos originales de encuestas.
- `data/processed/`: datos derivados de las transformaciones existentes.
- `requirements.txt`: dependencias declaradas.

## Entorno de desarrollo

Python 3.13.2 (entorno original). En Windows, desde la raíz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Seleccionar el intérprete de `.venv` en VS Code y usarlo como kernel de Jupyter. El notebook original presupone que el directorio de trabajo es `notebooks/`; revisar las operaciones de escritura antes de ejecutar, pues puede sobrescribir el CSV procesado. El entorno virtual no se versiona.

## Fuentes y derechos de uso

Encuestas publicadas por Sysarmy y OpenQube. Consultar las publicaciones originales:

- [Sysarmy](https://sysarmy.com/blog/)
- [Resultados 2025.1](https://sysarmy.com/blog/posts/resultados-de-la-encuesta-de-sueldos-2025-1/)
- [Resultados 2024.1](https://sysarmy.com/blog/posts/resultados-de-la-encuesta-de-sueldos-2024-1/)
- [Resultados 2023.2](https://sysarmy.com/blog/posts/resultados-de-la-encuesta-de-sueldos-2023-2/)

Los datos originales y derivados no se consideran propiedad del autor del código. Su redistribución y tratamiento están sujetos a las condiciones aplicables de cada fuente. Antes de publicar, comprobar las licencias de los archivos originales y revisar datos identificables, incluidos campos de texto libre y resultados derivados. No utilizar los registros para identificar participantes.

El código propio y la documentación original se distribuyen bajo la [licencia MIT](LICENSE). Esta licencia no se aplica a los archivos de encuestas de terceros en `data/raw/` ni a los datasets derivados de `data/processed/`; sus derechos de uso y redistribución dependen de las condiciones de las fuentes originales. Este proyecto es independiente y no implica afiliación ni respaldo de Sysarmy u OpenQube.

## Metodología de evolución

Documentar hallazgos de auditoría, especificar el comportamiento esperado, definir contratos e invariantes, diseñar pruebas y verificar las modificaciones antes de aceptar implementaciones asistidas por IA. Preservar los datos originales y distinguir los resultados observados de las hipótesis pendientes de comprobación.
