# Changelog - ZT-PassFlow GeoJSON Converter

Todos los cambios notables de este proyecto serán documentados en este archivo.

## [1.0.0] - 2025-11-24

### 🎉 Release Inicial

#### Características Principales
- ✅ **Conversión de formatos**: GeoJSON a Shapefile, GeoPackage y KML
- ✅ **Conversión por lotes**: Procesa múltiples archivos simultáneamente
- ✅ **Fusión de archivos**: Combina múltiples GeoJSON en un solo archivo de salida
- ✅ **Filtrado de propiedades**: Excluye atributos específicos de la conversión
- ✅ **Configuración persistente**: Guarda propiedades excluidas por defecto
- ✅ **Barra de progreso**: Visualiza el avance de conversiones múltiples
- ✅ **Soporte completo de geometrías**: Puntos, líneas y polígonos

#### Interfaz de Usuario
- Interfaz gráfica intuitiva con Qt Designer
- Selección múltiple de archivos
- Checkbox para fusionar archivos
- Campo de texto para propiedades excluidas
- Botón para restaurar configuración por defecto

#### Herramientas Adicionales
- **validate_geometries.py**: Herramienta de validación de geometrías
- Detecta geometrías degeneradas
- Valida GeoJSON y Shapefile
- Reporte detallado de errores y advertencias

#### Documentación
- README completo con instrucciones para macOS, Windows y Linux
- Guía de validación de geometrías
- Ejemplos de uso
- Casos de uso para análisis de transporte

#### Soporte de Plataformas
- macOS
- Windows
- Linux

#### Requisitos
- QGIS 3.0 o superior
- Python 3.6+

---

**Desarrollado por Zoff.tech** - https://zoff.tech  
**Autor:** Rodrigo Zoff (rodrigo@zoff.tech)
