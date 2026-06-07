# BYUTECH CloudBackup Node - Automated Backup

Este repositorio contiene una solución automatizada de infraestructura y administración de sistemas desarrollada bajo la suite de **BYUTECH**. El script está diseñado para empaquetar y respaldar de manera eficiente directorios críticos del sistema en entornos de servidores, asegurando la integridad de los datos locales antes de su transferencia o almacenamiento externo.

## Características principales
* **Compresión Estándar de Servidor:** Automatización del empaquetado de archivos utilizando el formato corporativo `.tar.gz` para optimizar el espacio en disco.
* **Trazabilidad Dinámica:** Nombramiento automatizado de respaldos incluyendo el identificador único del equipo (`Hostname`) y marcas de tiempo precisas (`Timestamp`) para evitar colisiones de datos.
* **Validación de Entorno:** Verificación e infraestructura lógica que comprueba la existencia de directorios origen y genera automáticamente rutas de salida seguras.

## Requisitos del Sistema
* Python 3.x
* Permisos de lectura/escritura en los discos y directorios seleccionados para el respaldo.

## Instrucciones de Uso

1. Modifique las variables de ruta en el bloque principal (`main`) del script para adaptarlas a sus necesidades:
```python
carpeta_a_respaldar = r"C:\Ruta\De\Origen"
carpeta_destino_respaldos = r"D:\Ruta\De\Destino"