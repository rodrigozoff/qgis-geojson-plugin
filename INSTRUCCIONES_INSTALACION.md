# 📥 Instalación Manual - ZT-PassFlow GeoJSON Converter

**Desarrollado por Zoff.tech**

## 🎯 Lo que necesitas

1. ✅ QGIS 3.0 o superior instalado
2. ✅ El archivo `geojson_converter-v1.0.0.zip` (que te enviamos)

## 📝 Instrucciones de Instalación

### En macOS 🍎

1. **Descarga el archivo ZIP** que te enviamos

2. **Descomprime el archivo ZIP**
   - Doble clic en `geojson_converter-v1.0.0.zip`
   - Se creará una carpeta llamada `geojson_converter`

3. **Copia la carpeta al directorio de plugins de QGIS:**
   
   **Opción A - Usando Finder:**
   - Abre Finder
   - Presiona `Cmd + Shift + G` (ir a carpeta)
   - Pega esta ruta:
     ```
     ~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/
     ```
   - Presiona Enter
   - Arrastra la carpeta `geojson_converter` a esta ubicación

   **Opción B - Usando Terminal:**
   ```bash
   cp -r ~/Downloads/geojson_converter ~/Library/Application\ Support/QGIS/QGIS3/profiles/default/python/plugins/
   ```

4. **Reinicia QGIS** (si ya lo tenías abierto)

5. **Activa el plugin:**
   - Abre QGIS
   - Ve al menú: `Complementos` → `Administrar e instalar complementos`
   - En la pestaña `Instalados`, busca "ZT-PassFlow GeoJSON Converter"
   - Marca la casilla ✅ para activarlo

6. **¡Listo!** Encontrarás el plugin en:
   - Menú: `Vector` → `ZT-PassFlow Converter` → `Convertir GeoJSON (ZT-PassFlow)`

---

### En Windows 🪟

1. **Descarga el archivo ZIP** que te enviamos

2. **Descomprime el archivo ZIP**
   - Clic derecho en `geojson_converter-v1.0.0.zip`
   - Selecciona "Extraer todo..."
   - Se creará una carpeta llamada `geojson_converter`

3. **Copia la carpeta al directorio de plugins de QGIS:**
   
   **Opción A - Usando Explorador de Windows:**
   - Presiona `Win + E` para abrir el Explorador
   - En la barra de dirección, pega esta ruta (reemplaza `TU_USUARIO` con tu nombre de usuario):
     ```
     C:\Users\TU_USUARIO\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins\
     ```
   - Presiona Enter
   - Arrastra la carpeta `geojson_converter` a esta ubicación

   **Opción B - Usando PowerShell:**
   ```powershell
   Copy-Item -Path "$env:USERPROFILE\Downloads\geojson_converter" -Destination "$env:APPDATA\QGIS\QGIS3\profiles\default\python\plugins\" -Recurse
   ```

4. **Reinicia QGIS** (si ya lo tenías abierto)

5. **Activa el plugin:**
   - Abre QGIS
   - Ve al menú: `Complementos` → `Administrar e instalar complementos`
   - En la pestaña `Instalados`, busca "ZT-PassFlow GeoJSON Converter"
   - Marca la casilla ✅ para activarlo

6. **¡Listo!** Encontrarás el plugin en:
   - Menú: `Vector` → `ZT-PassFlow Converter` → `Convertir GeoJSON (ZT-PassFlow)`

---

### En Linux 🐧

1. **Descarga el archivo ZIP** que te enviamos

2. **Descomprime el archivo ZIP**
   ```bash
   unzip geojson_converter-v1.0.0.zip
   ```

3. **Copia la carpeta al directorio de plugins de QGIS:**
   ```bash
   mkdir -p ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   cp -r geojson_converter ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   ```

4. **Reinicia QGIS** (si ya lo tenías abierto)

5. **Activa el plugin:**
   - Abre QGIS
   - Ve al menú: `Complementos` → `Administrar e instalar complementos`
   - En la pestaña `Instalados`, busca "ZT-PassFlow GeoJSON Converter"
   - Marca la casilla ✅ para activarlo

6. **¡Listo!** Encontrarás el plugin en:
   - Menú: `Vector` → `ZT-PassFlow Converter` → `Convertir GeoJSON (ZT-PassFlow)`

---

## 🚀 Cómo Usar el Plugin

### Conversión Simple

1. Abre QGIS
2. Ve a `Vector` → `ZT-PassFlow Converter` → `Convertir GeoJSON (ZT-PassFlow)`
3. Selecciona tu archivo GeoJSON
4. Elige el directorio de salida
5. Selecciona el formato (Shapefile, GeoPackage o KML)
6. Haz clic en OK

### Conversión de Múltiples Archivos

1. En el diálogo, selecciona múltiples archivos GeoJSON (Cmd+clic en Mac, Ctrl+clic en Windows)
2. El plugin los convertirá todos automáticamente
3. Verás una barra de progreso

### Fusionar Archivos

1. Selecciona múltiples archivos GeoJSON
2. Marca la casilla ✅ "Fusionar todos los archivos en uno solo"
3. Especifica un nombre para el archivo fusionado
4. Haz clic en OK

### Filtrar Propiedades

1. En "Propiedades a excluir", escribe los nombres de campos que no quieres incluir
2. Sepáralos con comas: `_id, internal_id, temp_field`
3. Marca "Guardar como configuración por defecto" para usar estos filtros siempre

---

## ❓ Solución de Problemas

### "No encuentro el plugin en el menú"
- Verifica que esté activado en `Complementos` → `Administrar e instalar complementos`
- Reinicia QGIS

### "El plugin no aparece en la lista de instalados"
- Verifica que copiaste la carpeta en la ubicación correcta
- La carpeta debe llamarse exactamente `geojson_converter`
- Reinicia QGIS

### "Error al cargar el plugin"
- Asegúrate de tener QGIS 3.0 o superior
- Verifica que todos los archivos del ZIP se hayan copiado correctamente

### "Las líneas se ven como puntos"
- Esto es un problema de simbología en QGIS, no del plugin
- Clic derecho en la capa → Propiedades → Simbología
- Cambia a "Línea simple" y aumenta el grosor

---

## 📧 Soporte

Si tienes problemas con la instalación o uso del plugin:

**Email:** rodrigo@zoff.tech  
**Web:** https://zoff.tech

---

## 📦 Características del Plugin

- ✅ Convierte GeoJSON a Shapefile, GeoPackage y KML
- ✅ Conversión por lotes de múltiples archivos
- ✅ Fusión de archivos en uno solo
- ✅ Filtrado de propiedades/atributos
- ✅ Barra de progreso
- ✅ Configuración persistente
- ✅ Interfaz intuitiva

---

**Desarrollado por Zoff.tech** - Soluciones tecnológicas para análisis de transporte y movilidad urbana.
