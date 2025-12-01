# ZT-PassFlow GeoJSON Converter - Plugin QGIS

**Desarrollado por [Zoff.tech](https://zoff.tech)**

Plugin oficial de **ZT-PassFlow** para QGIS que convierte archivos GeoJSON a formatos compatibles con herramientas de análisis geoespacial en transporte.

---

**Zoff.tech** - Soluciones tecnológicas innovadoras para análisis de transporte y movilidad urbana.

## Características

- ✅ Convierte GeoJSON a **Shapefile** (.shp)
- ✅ Convierte GeoJSON a **GeoPackage** (.gpkg)
- ✅ Convierte GeoJSON a **KML** (.kml)
- ✅ **Conversión por lotes**: Procesa múltiples archivos simultáneamente
- ✅ **Fusión de archivos**: Combina múltiples GeoJSON en un solo archivo de salida
- ✅ **Barra de progreso**: Visualiza el avance de conversiones múltiples
- ✅ **Filtrado de propiedades**: Excluye atributos específicos de la conversión
- ✅ **Configuración persistente**: Guarda propiedades excluidas por defecto
- ✅ Soporta geometrías de **puntos, líneas y polígonos**
- ✅ Interfaz gráfica intuitiva
- ✅ Agrega automáticamente las capas convertidas al proyecto

## Instalación

### Opción 1: Instalación Manual (Recomendada)

#### En macOS

1. **Localiza la carpeta de plugins de QGIS:**
   ```
   ~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/
   ```

2. **Copia la carpeta del plugin:**
   ```bash
   cp -r geojson_converter ~/Library/Application\ Support/QGIS/QGIS3/profiles/default/python/plugins/
   ```

3. **Reinicia QGIS**

4. **Activa el plugin:**
   - Ve a `Complementos` → `Administrar e instalar complementos`
   - Busca "ZT-PassFlow GeoJSON Converter"
   - Marca la casilla para activarlo

#### En Windows

1. **Localiza la carpeta de plugins de QGIS:**
   ```
   C:\Users\TU_USUARIO\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins\
   ```
   
   **Nota:** Reemplaza `TU_USUARIO` con tu nombre de usuario de Windows.
   
   **Tip:** Puedes pegar esta ruta en el Explorador de Windows (Win+E) y presionar Enter.

2. **Copia la carpeta del plugin:**
   - Abre el Explorador de Windows
   - Navega hasta donde descargaste/clonaste el plugin
   - Copia la carpeta `geojson_converter` completa
   - Pégala en la ruta del paso 1

   O usando PowerShell:
   ```powershell
   Copy-Item -Path ".\geojson_converter" -Destination "$env:APPDATA\QGIS\QGIS3\profiles\default\python\plugins\" -Recurse
   ```

3. **Reinicia QGIS**

4. **Activa el plugin:**
   - Ve a `Complementos` → `Administrar e instalar complementos`
   - Busca "ZT-PassFlow GeoJSON Converter"
   - Marca la casilla para activarlo

#### En Linux

1. **Localiza la carpeta de plugins de QGIS:**
   ```
   ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   ```

2. **Copia la carpeta del plugin:**
   ```bash
   cp -r geojson_converter ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   ```
   
   Si la carpeta no existe, créala primero:
   ```bash
   mkdir -p ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   cp -r geojson_converter ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
   ```

3. **Reinicia QGIS**

4. **Activa el plugin:**
   - Ve a `Complementos` → `Administrar e instalar complementos`
   - Busca "ZT-PassFlow GeoJSON Converter"
   - Marca la casilla para activarlo

### Opción 2: Desde el código fuente

Si estás en el directorio del proyecto, usa estos comandos según tu sistema operativo:

**macOS:**
```bash
mkdir -p ~/Library/Application\ Support/QGIS/QGIS3/profiles/default/python/plugins/
cp -r geojson_converter ~/Library/Application\ Support/QGIS/QGIS3/profiles/default/python/plugins/
```

**Linux:**
```bash
mkdir -p ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
cp -r geojson_converter ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/
```

**Windows (PowerShell):**
```powershell
New-Item -ItemType Directory -Force -Path "$env:APPDATA\QGIS\QGIS3\profiles\default\python\plugins\"
Copy-Item -Path ".\geojson_converter" -Destination "$env:APPDATA\QGIS\QGIS3\profiles\default\python\plugins\" -Recurse
```

## Uso

1. **Abre QGIS**

2. **Accede al plugin:**
   - Menú: `Vector` → `GeoJSON Converter` → `Convertir GeoJSON`
   - O usa el botón en la barra de herramientas

3. **Selecciona tus archivos GeoJSON:**
   - Haz clic en "Examinar..." junto a "Archivo de entrada"
   - Selecciona uno o múltiples archivos `.geojson` o `.json`
   - Para selección múltiple: mantén presionado `Cmd` (Mac) o `Ctrl` (Windows/Linux) mientras haces clic
   - El plugin mostrará "X archivos seleccionados" si seleccionaste varios

4. **Configura la salida:**
   - **Formato:** Elige entre Shapefile, GeoPackage o KML
   - **Nombre:** Define el nombre del archivo de salida (sin extensión)
   - **Directorio:** Selecciona dónde guardar el archivo

5. **Filtrar propiedades (opcional):**
   - En la sección "Filtrar propiedades", ingresa los nombres de las propiedades que deseas excluir (una por línea)
   - Ejemplos: `_id`, `internal_id`, `temp_field`, `metadata`
   - Marca "Guardar como configuración por defecto" para usar estos filtros en futuras conversiones
   - Usa "Restaurar por defecto" para volver a la configuración inicial

6. **Haz clic en OK**

El archivo convertido se agregará automáticamente a tu proyecto QGIS.

## Conversión por Lotes

El plugin soporta dos modos de conversión múltiple:

### Modo 1: Un archivo por cada GeoJSON

1. **Selecciona múltiples archivos** en el diálogo de apertura (Cmd+clic en Mac, Ctrl+clic en Windows/Linux)
2. **Deja desmarcado** "Fusionar todos los archivos en uno solo"
3. **Opcional:** Deja el campo "Nombre de salida" vacío - cada archivo mantendrá su nombre original
4. El plugin mostrará una **barra de progreso** con el estado de cada conversión
5. Al finalizar, verás un **resumen** con:
   - Número de archivos convertidos exitosamente
   - Archivos que fallaron (si los hay)
   - Propiedades excluidas aplicadas

**Resultado:** Si seleccionas `ruta1.geojson`, `ruta2.geojson`, `ruta3.geojson`, obtendrás `ruta1.shp`, `ruta2.shp`, `ruta3.shp`

### Modo 2: Fusionar todos en un solo archivo

1. **Selecciona múltiples archivos** en el diálogo de apertura
2. **Marca** "Fusionar todos los archivos en uno solo"
3. **Especifica un nombre de salida** (obligatorio para fusión)
4. El plugin:
   - Cargará todos los archivos
   - Combinará todas las geometrías y atributos
   - Generará un único archivo de salida
5. Verás un mensaje con el total de features fusionados

**Resultado:** Si seleccionas `ruta1.geojson`, `ruta2.geojson`, `ruta3.geojson` y defines nombre "todas_rutas", obtendrás un único `todas_rutas.shp` con todas las geometrías

### Casos de Uso

**Archivos separados:**
- Mantener organización por zonas, rutas o períodos
- Análisis independiente de cada dataset
- Compartir archivos específicos con diferentes equipos

**Archivo fusionado:**
- Análisis global de toda la red de transporte
- Visualización unificada en un mapa
- Reducir cantidad de archivos para gestión más simple
- Generar un dataset consolidado para reportes

### Ventajas

- ⚡ **Ahorra tiempo**: Convierte decenas de archivos en una sola operación
- 📊 **Progreso en tiempo real**: Ve qué archivo se está procesando
- ✅ **Reporte detallado**: Identifica rápidamente archivos problemáticos
- 🔄 **Cancelable**: Detén el proceso en cualquier momento
- 🔀 **Flexible**: Elige entre archivos separados o fusionados según tu necesidad

## Formatos Soportados

### Shapefile (.shp)
- Formato estándar de ESRI
- Compatible con la mayoría de software GIS
- Ideal para compartir con usuarios de ArcGIS

### GeoPackage (.gpkg)
- Formato moderno basado en SQLite
- Soporta múltiples capas en un solo archivo
- Sin límite de 2GB como Shapefile
- Recomendado para proyectos nuevos

### KML (.kml)
- Compatible con Google Earth
- Ideal para visualización web
- Útil para presentaciones

## Filtrado de Propiedades

El plugin permite excluir propiedades/atributos específicos durante la conversión:

### Propiedades Excluidas por Defecto

- `_id` - IDs internos temporales
- `internal_id` - Identificadores de sistema
- `temp_field` - Campos temporales
- `metadata` - Metadatos internos
- `raw_data` - Datos sin procesar

### Configuración Personalizada

1. **Por conversión:** Modifica la lista de propiedades excluidas solo para la conversión actual
2. **Por defecto:** Marca "Guardar como configuración por defecto" para que tus preferencias se apliquen a todas las conversiones futuras
3. **Restaurar:** Usa el botón "Restaurar por defecto" para volver a la configuración inicial

### Casos de Uso

- Excluir campos técnicos que no son relevantes para el análisis
- Reducir el tamaño del archivo eliminando metadatos innecesarios
- Simplificar la estructura de datos para usuarios finales
- Cumplir con requisitos de privacidad excluyendo campos sensibles

## Casos de Uso con ZT-PassFlow

Este plugin es ideal para usuarios de **ZT-PassFlow** que necesitan:

- Convertir datos de flujo de pasajeros exportados desde ZT-PassFlow a Shapefile para análisis en ArcGIS u otro software GIS
- Preparar datos de rutas y paradas de transporte público para herramientas de planificación
- Compartir análisis de movilidad con equipos que usan diferentes plataformas GIS
- Visualizar patrones de flujo de pasajeros en Google Earth (formato KML)
- Integrar datos de ZT-PassFlow con otros sistemas de información geográfica
- Generar reportes geoespaciales para stakeholders que requieren formatos tradicionales

## Requisitos

- QGIS 3.0 o superior
- Python 3.6+

## Solución de Problemas

### El plugin no aparece en el menú

1. Verifica que la carpeta esté en la ubicación correcta
2. Asegúrate de que el nombre de la carpeta sea exactamente `geojson_converter`
3. Reinicia QGIS completamente

### Error al convertir

- Verifica que tu archivo GeoJSON sea válido
- Prueba abriendo el GeoJSON directamente en QGIS primero
- Asegúrate de tener permisos de escritura en el directorio de salida

### El archivo GeoJSON no se carga

- Verifica que tenga extensión `.geojson` o `.json`
- Comprueba que el archivo tenga una estructura GeoJSON válida
- Prueba validar el GeoJSON en: https://geojsonlint.com/

## Desarrollo

### Estructura del Plugin

```
geojson_converter/
├── __init__.py                          # Punto de entrada
├── metadata.txt                         # Metadatos del plugin
├── geojson_converter.py                 # Clase principal
├── geojson_converter_dialog.py          # Lógica del diálogo
├── geojson_converter_dialog_base.ui     # Interfaz gráfica (Qt Designer)
├── icon.png                             # Icono (opcional)
└── README.md                            # Este archivo
```

### Modificar el Plugin

Para editar la interfaz gráfica:
1. Abre `geojson_converter_dialog_base.ui` con Qt Designer
2. Realiza tus cambios
3. Guarda el archivo

Para agregar más formatos:
1. Edita `geojson_converter.py`
2. Agrega el formato en el diccionario `format_info`
3. Agrega la opción en el archivo `.ui`

## Licencia

Este plugin es software libre y puede ser usado, modificado y distribuido libremente.

## Acerca de ZT-PassFlow

**ZT-PassFlow** es un producto de **Zoff.tech** especializado en análisis de flujo de pasajeros y movilidad urbana. Este plugin facilita la exportación de datos desde ZT-PassFlow a formatos estándar de la industria GIS.

Para más información sobre ZT-PassFlow, visita: https://zoff.tech

## Autor

**Rodrigo Zoff** - Zoff.tech  
Soluciones tecnológicas para análisis de transporte y movilidad urbana.

## Soporte

Para soporte técnico o consultas sobre ZT-PassFlow:
- Email: rodrigo@zoff.tech
- Web: https://zoff.tech

## Contribuciones

¡Las contribuciones son bienvenidas! Si encuentras un bug o tienes una sugerencia, por favor crea un issue en el repositorio.
