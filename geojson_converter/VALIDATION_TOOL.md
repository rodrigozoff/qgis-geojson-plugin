# 🔍 Herramienta de Validación de Geometrías - ZT-PassFlow

**Desarrollado por [Zoff.tech](https://zoff.tech)**

Herramienta para validar archivos GeoJSON y Shapefile generados por el plugin ZT-PassFlow GeoJSON Converter. Parte del ecosistema de soluciones tecnológicas de Zoff.tech para análisis de transporte y movilidad urbana.

## 📋 Características

- ✅ Valida archivos **GeoJSON** individuales
- ✅ Valida archivos **Shapefile** individuales (requiere GDAL)
- ✅ Valida **directorios completos**
- ✅ Detecta **geometrías degeneradas** (líneas que se ven como puntos)
- ✅ Verifica **tipos de geometría**
- ✅ Cuenta **features por tipo**
- ✅ Lista **propiedades/atributos**
- ✅ Identifica **problemas comunes**

## 🚀 Uso

### Validar un directorio completo

```bash
python3 validate_geometries.py ejemplo
```

### Validar un archivo GeoJSON

```bash
python3 validate_geometries.py archivo.geojson
```

### Validar un Shapefile

```bash
python3 validate_geometries.py archivo.shp
```

## 📊 Resultados de tu Validación

### ✅ Archivos Validados

**ferro-procesado.geojson**
- Total features: 174
- Tipos: 173 Puntos, 1 Polígono
- Estado: ✅ Todas las geometrías válidas
- Propiedades: 8 campos

**ferro.geojson**
- Total features: 23
- Tipos: 12 LineString, 10 Puntos, 1 Polígono
- Estado: ✅ Todas las geometrías válidas
- Propiedades: 5 campos

**ferro-rutas-pesimista-2-30-20251122-19-45.geojson**
- Total features: 251
- Tipos: 77 LineString, 173 Puntos, 1 Polígono
- Estado: ✅ Todas las geometrías válidas
- Propiedades: 27 campos

### 🎉 Conclusión

**Todos tus archivos GeoJSON son válidos y tienen geometrías correctas.**

Las LineString tienen múltiples coordenadas diferentes, por lo que deberían verse como líneas en QGIS, no como puntos.

## 🔍 Problemas que Detecta

### ❌ Errores Críticos

- LineString con menos de 2 puntos
- Puntos sin coordenadas válidas
- Polígonos con menos de 4 puntos
- Archivos JSON mal formados
- Geometrías inválidas en Shapefile

### ⚠️ Advertencias

- LineString con puntos duplicados (se verá como punto)
- LineString con todos los puntos iguales (se verá como punto)
- Líneas muy cortas o degeneradas en Shapefile
- Problemas de CRS

## 🛠️ Instalación de GDAL (Opcional)

Para validar Shapefiles, necesitas GDAL:

### macOS
```bash
brew install gdal
pip3 install gdal
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get install gdal-bin python3-gdal
```

### Windows
```bash
pip install gdal
```

O descarga desde: https://www.gisinternals.com/

## 📖 Interpretación de Resultados

### Si ves líneas como puntos en QGIS pero la validación dice que son válidas:

1. **Verifica la simbología en QGIS:**
   - Clic derecho en la capa → Propiedades → Simbología
   - Asegúrate de que sea "Línea simple" no "Marcador simple"

2. **Verifica el CRS:**
   - Compara el CRS de la capa con el del proyecto
   - Reproyecta si es necesario

3. **Aumenta el grosor de línea:**
   - En Simbología, aumenta el grosor a 1-2mm

4. **Haz zoom:**
   - Clic derecho → Zoom a la capa
   - Las líneas muy cortas pueden no verse desde lejos

## 💡 Ejemplos de Salida

### ✅ Geometría Válida
```
✅ Total de features: 23
📊 Tipos de Geometría:
   • LineString: 12
   • Point: 10
✅ Todas las geometrías son válidas
```

### ⚠️ Geometría Degenerada
```
⚠️  Feature 5: LineString con puntos duplicados (se verá como punto)
⚠️  Feature 12: LineString con todos los puntos iguales (se verá como punto)
```

### ❌ Geometría Inválida
```
❌ Feature 3: LineString con menos de 2 puntos (1 puntos)
❌ Feature 8: Geometría inválida
```

## 🔗 Integración con el Plugin

Esta herramienta complementa el plugin ZT-PassFlow GeoJSON Converter:

1. **Antes de convertir:** Valida tus GeoJSON originales
2. **Después de convertir:** Verifica que los Shapefile se generaron correctamente
3. **Diagnóstico:** Identifica por qué las líneas se ven como puntos

## 📝 Notas

- La herramienta funciona sin GDAL para GeoJSON
- Para validar Shapefile, GDAL es necesario
- Los resultados se muestran en consola con colores y emojis
- Soporta validación por lotes de múltiples archivos

## 🐛 Solución de Problemas

**"GDAL no está instalado"**
- La validación de GeoJSON funciona sin GDAL
- Para Shapefile, instala GDAL (ver sección de instalación)

**"No se pudo abrir el archivo"**
- Verifica que la ruta sea correcta
- Asegúrate de que el archivo exista
- Para Shapefile, verifica que todos los archivos (.shp, .shx, .dbf) estén presentes

## 📧 Soporte

Para reportar problemas o sugerencias sobre la herramienta de validación, contacta a:
- Email: rodrigo@zoff.tech
- Web: https://zoff.tech
