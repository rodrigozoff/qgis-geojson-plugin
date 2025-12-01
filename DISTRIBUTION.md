# 📦 Guía de Distribución - ZT-PassFlow GeoJSON Converter

**Desarrollado por Zoff.tech**

Esta guía explica cómo distribuir el plugin de QGIS a usuarios finales.

## 🎯 Opciones de Distribución

### 1. Repositorio Oficial de QGIS ⭐ (Recomendado)

**Ventajas:**
- Máxima visibilidad global
- Instalación con un clic desde QGIS
- Actualizaciones automáticas
- Estadísticas de descargas

**Pasos:**

1. **Preparar el plugin:**
   ```bash
   # Crear icono (si no existe)
   # Archivo: icon.png (64x64 px mínimo, 256x256 recomendado)
   ```

2. **Crear archivo ZIP:**
   ```bash
   cd /Users/rodrigozoff/qgis
   zip -r geojson_converter.zip geojson_converter \
     -x "*.git*" "*__pycache__*" "*ejemplo*" "*.pyc"
   ```

3. **Subir al repositorio:**
   - Ir a: https://plugins.qgis.org/
   - Crear cuenta o iniciar sesión
   - Clic en "Share a plugin"
   - Subir el ZIP
   - Completar formulario con información del `metadata.txt`

4. **Esperar aprobación:**
   - El equipo de QGIS revisará el código
   - Recibirás notificación por email
   - Una vez aprobado, estará disponible para todos

**URL del plugin:** `https://plugins.qgis.org/plugins/geojson_converter/`

---

### 2. GitHub Releases 🚀

**Ventajas:**
- Control total sobre versiones
- Comunidad puede reportar issues
- Código abierto y transparente
- Fácil colaboración

**Pasos:**

1. **Crear repositorio en GitHub:**
   ```bash
   cd /Users/rodrigozoff/qgis
   git init
   git add geojson_converter/
   git commit -m "Initial commit: ZT-PassFlow GeoJSON Converter v1.0.0"
   git remote add origin https://github.com/zofftech/zt-passflow-converter.git
   git push -u origin main
   ```

2. **Crear release:**
   ```bash
   # Crear tag
   git tag -a v1.0.0 -m "Release v1.0.0"
   git push origin v1.0.0
   ```

3. **En GitHub:**
   - Ve a "Releases" → "Create a new release"
   - Selecciona el tag v1.0.0
   - Sube el archivo ZIP
   - Agrega notas de la versión

**URL de descarga:** `https://github.com/zofftech/zt-passflow-converter/releases`

---

### 3. Sitio Web de Zoff.tech 🌐

**Ventajas:**
- Control total de la distribución
- Branding de Zoff.tech
- Estadísticas propias
- Integración con otros productos

**Pasos:**

1. **Crear página de descarga:**
   ```
   https://zoff.tech/zt-passflow/plugins/qgis-converter
   ```

2. **Incluir:**
   - Descripción del plugin
   - Capturas de pantalla
   - Video tutorial
   - Botón de descarga del ZIP
   - Instrucciones de instalación
   - Changelog

3. **Promocionar:**
   - Blog post de lanzamiento
   - Redes sociales
   - Newsletter a usuarios de ZT-PassFlow

---

### 4. Repositorio Personalizado de QGIS 🔧

Crea tu propio repositorio de plugins para usuarios de ZT-PassFlow.

**Crear archivo XML:**

```xml
<?xml version="1.0"?>
<plugins>
  <pyqgis_plugin name="ZT-PassFlow GeoJSON Converter" version="1.0.0">
    <description>Convierte GeoJSON a Shapefile, GeoPackage y KML</description>
    <about>Plugin oficial de ZT-PassFlow para conversión de archivos GeoJSON</about>
    <version>1.0.0</version>
    <qgis_minimum_version>3.0</qgis_minimum_version>
    <homepage>https://zoff.tech/zt-passflow</homepage>
    <file_name>geojson_converter.zip</file_name>
    <icon>https://zoff.tech/plugins/icon.png</icon>
    <author_name>Rodrigo Zoff</author_name>
    <download_url>https://zoff.tech/plugins/geojson_converter.zip</download_url>
    <uploaded_by>Zoff.tech</uploaded_by>
    <create_date>2025-11-24</create_date>
    <update_date>2025-11-24</update_date>
    <experimental>False</experimental>
    <deprecated>False</deprecated>
    <tracker>https://github.com/zofftech/zt-passflow-converter/issues</tracker>
    <repository>https://github.com/zofftech/zt-passflow-converter</repository>
    <tags>geojson,shapefile,conversion,transport,zofftech,passflow</tags>
  </pyqgis_plugin>
</plugins>
```

**Configurar en QGIS:**
- Usuarios agregan: `https://zoff.tech/plugins/plugins.xml`
- En: Complementos → Configuración → Agregar repositorio

---

## 📝 Checklist Pre-Distribución

### Archivos Requeridos
- [x] `metadata.txt` completo y actualizado
- [x] `README.md` con instrucciones claras
- [x] `__init__.py` con classFactory
- [ ] `icon.png` (64x64 px mínimo)
- [x] Todos los archivos `.py` con headers
- [x] `.gitignore` configurado

### Calidad del Código
- [x] Sin errores de sintaxis
- [x] Funciones documentadas
- [x] Manejo de errores implementado
- [x] Mensajes de usuario claros
- [x] Validación de entrada

### Documentación
- [x] README completo
- [x] Instrucciones de instalación (macOS, Windows, Linux)
- [x] Ejemplos de uso
- [x] Casos de uso explicados
- [x] Información de contacto

### Testing
- [ ] Probado en QGIS 3.x
- [ ] Probado en diferentes sistemas operativos
- [ ] Conversión de diferentes tipos de geometrías
- [ ] Conversión por lotes
- [ ] Fusión de archivos
- [ ] Filtrado de propiedades

---

## 🚀 Proceso de Release

### 1. Preparar Release

```bash
# Actualizar versión en metadata.txt
# version=1.0.0

# Crear CHANGELOG
echo "## v1.0.0 - 2025-11-24
- Conversión de GeoJSON a Shapefile, GeoPackage, KML
- Soporte para conversión por lotes
- Fusión de múltiples archivos
- Filtrado de propiedades
- Interfaz gráfica intuitiva" > CHANGELOG.md
```

### 2. Crear ZIP

```bash
cd /Users/rodrigozoff/qgis
zip -r geojson_converter-v1.0.0.zip geojson_converter \
  -x "*.git*" "*__pycache__*" "*.pyc" "*ejemplo*" "*.DS_Store"
```

### 3. Verificar ZIP

```bash
unzip -l geojson_converter-v1.0.0.zip
```

### 4. Distribuir

Sube el ZIP a las plataformas elegidas.

---

## 📊 Promoción

### Canales Recomendados

1. **Sitio web de Zoff.tech**
   - Página dedicada al plugin
   - Blog post de lanzamiento
   - Video tutorial

2. **Redes Sociales**
   - LinkedIn (audiencia profesional)
   - Twitter/X (comunidad GIS)
   - YouTube (tutorial en video)

3. **Comunidad QGIS**
   - Lista de correo de QGIS
   - Foros de GIS
   - Grupos de LinkedIn de GIS

4. **Clientes de ZT-PassFlow**
   - Email directo
   - Newsletter
   - Documentación actualizada

### Mensaje de Lanzamiento

```
🎉 Nuevo Plugin QGIS: ZT-PassFlow GeoJSON Converter

Convierte tus datos de ZT-PassFlow a formatos estándar:
✅ Shapefile
✅ GeoPackage  
✅ KML

Características:
• Conversión por lotes
• Fusión de archivos
• Filtrado de propiedades
• 100% gratuito y open source

Descarga: https://zoff.tech/plugins
Desarrollado por Zoff.tech
```

---

## 🔄 Actualizaciones Futuras

### Versionado Semántico

- **v1.0.0** - Release inicial
- **v1.1.0** - Nuevas características
- **v1.0.1** - Corrección de bugs

### Proceso de Actualización

1. Actualizar `metadata.txt` con nueva versión
2. Actualizar `CHANGELOG.md`
3. Crear nuevo ZIP
4. Subir a repositorio oficial (si aplica)
5. Crear nuevo release en GitHub
6. Notificar a usuarios

---

## 📞 Soporte

**Email:** rodrigo@zoff.tech  
**Web:** https://zoff.tech  
**GitHub:** https://github.com/zofftech/zt-passflow-converter

---

**Desarrollado por Zoff.tech** - Soluciones tecnológicas para análisis de transporte y movilidad urbana.
