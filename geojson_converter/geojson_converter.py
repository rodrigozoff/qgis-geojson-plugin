# -*- coding: utf-8 -*-
"""
ZT-PassFlow GeoJSON Converter Plugin - Clase Principal

Desarrollado por Zoff.tech (https://zoff.tech)
Autor: Rodrigo Zoff (rodrigo@zoff.tech)

Plugin oficial de ZT-PassFlow para conversión de archivos GeoJSON
a formatos estándar de la industria GIS.
"""

from qgis.PyQt.QtCore import QSettings, QTranslator, QCoreApplication, Qt
from qgis.PyQt.QtGui import QIcon
from qgis.PyQt.QtWidgets import QAction, QFileDialog, QMessageBox, QProgressDialog
from qgis.core import (QgsProject, QgsVectorLayer, QgsVectorFileWriter, 
                       QgsCoordinateReferenceSystem, QgsWkbTypes)
import os.path


class GeoJSONConverter:
    """Plugin QGIS oficial de ZT-PassFlow para convertir GeoJSON a otros formatos"""

    def __init__(self, iface):
        """Constructor
        
        :param iface: Interfaz de QGIS
        :type iface: QgsInterface
        """
        self.iface = iface
        self.plugin_dir = os.path.dirname(__file__)
        
        # Inicializar variables
        self.actions = []
        self.menu = '&ZT-PassFlow Converter'
        self.toolbar = self.iface.addToolBar('ZT-PassFlow Converter')
        self.toolbar.setObjectName('ZTPassFlowConverter')

    def add_action(
        self,
        icon_path,
        text,
        callback,
        enabled_flag=True,
        add_to_menu=True,
        add_to_toolbar=True,
        status_tip=None,
        whats_this=None,
        parent=None):
        """Agrega un elemento al menú y toolbar"""

        icon = QIcon(icon_path)
        action = QAction(icon, text, parent)
        action.triggered.connect(callback)
        action.setEnabled(enabled_flag)

        if status_tip is not None:
            action.setStatusTip(status_tip)

        if whats_this is not None:
            action.setWhatsThis(whats_this)

        if add_to_toolbar:
            self.toolbar.addAction(action)

        if add_to_menu:
            self.iface.addPluginToVectorMenu(
                self.menu,
                action)

        self.actions.append(action)

        return action

    def initGui(self):
        """Crea las entradas del menú y los iconos del toolbar"""
        
        icon_path = os.path.join(self.plugin_dir, 'icon.png')
        if not os.path.exists(icon_path):
            icon_path = ''
            
        self.add_action(
            icon_path,
            text='Convertir GeoJSON (ZT-PassFlow)',
            callback=self.run,
            parent=self.iface.mainWindow())

    def unload(self):
        """Elimina el plugin del menú y toolbar"""
        for action in self.actions:
            self.iface.removePluginVectorMenu(
                '&ZT-PassFlow Converter',
                action)
            self.iface.removeToolBarIcon(action)
        del self.toolbar

    def run(self):
        """Ejecuta el método principal del plugin"""
        from .geojson_converter_dialog import GeoJSONConverterDialog
        
        # Crear el diálogo
        dlg = GeoJSONConverterDialog()
        
        # Mostrar el diálogo
        result = dlg.exec_()
        
        # Si el usuario presionó OK
        if result:
            input_files = dlg.input_files
            output_dir = dlg.output_dir
            output_format = dlg.output_format
            output_name = dlg.output_name
            excluded_properties = dlg.excluded_properties
            merge_files = dlg.merge_files
            
            if not input_files or not output_dir:
                QMessageBox.warning(
                    None,
                    "Error",
                    "Debe seleccionar al menos un archivo GeoJSON y un directorio de salida"
                )
                return
            
            # Procesar múltiples archivos
            self.convert_multiple_files(
                input_files,
                output_dir,
                output_format,
                output_name,
                excluded_properties,
                merge_files
            )

    def convert_multiple_files(self, input_files, output_dir, output_format, output_name, excluded_properties, merge_files=False):
        """Convierte múltiples archivos GeoJSON
        
        :param input_files: Lista de rutas de archivos GeoJSON
        :param output_dir: Directorio de salida
        :param output_format: Formato de salida
        :param output_name: Nombre base (solo para archivo único)
        :param excluded_properties: Lista de propiedades a excluir
        :param merge_files: Si True, fusiona todos los archivos en uno solo
        """
        # Si se debe fusionar, usar método especial
        if merge_files and len(input_files) > 1:
            self.merge_and_convert(
                input_files,
                output_dir,
                output_format,
                output_name,
                excluded_properties
            )
            return
        total_files = len(input_files)
        
        # Crear diálogo de progreso
        progress = QProgressDialog(
            "Convirtiendo archivos...",
            "Cancelar",
            0,
            total_files,
            self.iface.mainWindow()
        )
        progress.setWindowModality(Qt.WindowModal)
        progress.setWindowTitle("ZT-PassFlow Converter")
        
        successful = 0
        failed = 0
        failed_files = []
        
        # Procesar cada archivo
        for i, input_file in enumerate(input_files):
            if progress.wasCanceled():
                break
            
            # Actualizar progreso
            file_name = os.path.basename(input_file)
            progress.setLabelText(f"Convirtiendo {i+1}/{total_files}: {file_name}")
            progress.setValue(i)
            
            # Determinar nombre de salida
            if total_files == 1 and output_name:
                current_output_name = output_name
            else:
                current_output_name = os.path.splitext(os.path.basename(input_file))[0]
            
            # Convertir archivo
            success = self.convert_geojson(
                input_file,
                output_dir,
                output_format,
                current_output_name,
                excluded_properties
            )
            
            if success:
                successful += 1
            else:
                failed += 1
                failed_files.append(file_name)
        
        progress.setValue(total_files)
        progress.close()
        
        # Mostrar resumen
        self.show_conversion_summary(successful, failed, failed_files, output_format, excluded_properties)
    
    def show_conversion_summary(self, successful, failed, failed_files, output_format, excluded_properties):
        """Muestra un resumen de la conversión por lotes
        
        :param successful: Número de archivos convertidos exitosamente
        :param failed: Número de archivos que fallaron
        :param failed_files: Lista de nombres de archivos que fallaron
        :param output_format: Formato de salida
        :param excluded_properties: Propiedades excluidas
        """
        total = successful + failed
        
        if failed == 0:
            # Todo exitoso
            excluded_msg = ""
            if excluded_properties:
                excluded_msg = f"\nPropiedades excluidas: {len(excluded_properties)}"
            
            if total == 1:
                message = f"Archivo convertido exitosamente a {output_format}{excluded_msg}"
            else:
                message = f"{successful} archivos convertidos exitosamente a {output_format}{excluded_msg}"
            
            QMessageBox.information(
                None,
                "Éxito",
                message
            )
        elif successful == 0:
            # Todo falló
            message = f"Error al convertir {failed} archivo(s).\n\nVerifique que los archivos GeoJSON sean válidos."
            QMessageBox.critical(
                None,
                "Error",
                message
            )
        else:
            # Algunos exitosos, algunos fallidos
            failed_list = "\n".join([f"  • {f}" for f in failed_files[:10]])
            if len(failed_files) > 10:
                failed_list += f"\n  ... y {len(failed_files) - 10} más"
            
            message = f"Conversión completada con advertencias:\n\n"
            message += f"✓ Exitosos: {successful}\n"
            message += f"✗ Fallidos: {failed}\n\n"
            message += f"Archivos con error:\n{failed_list}"
            
            QMessageBox.warning(
                None,
                "Conversión Completada",
                message
            )
    
    def merge_and_convert(self, input_files, output_dir, output_format, output_name, excluded_properties):
        """Fusiona múltiples archivos GeoJSON en uno solo y lo convierte
        
        :param input_files: Lista de rutas de archivos GeoJSON
        :param output_dir: Directorio de salida
        :param output_format: Formato de salida
        :param output_name: Nombre del archivo fusionado
        :param excluded_properties: Lista de propiedades a excluir
        """
        from qgis.core import QgsVectorLayer, QgsFeature, QgsFields, QgsWkbTypes, QgsCoordinateReferenceSystem
        
        try:
            # Crear diálogo de progreso
            progress = QProgressDialog(
                "Fusionando archivos...",
                "Cancelar",
                0,
                len(input_files) + 1,
                self.iface.mainWindow()
            )
            progress.setWindowModality(Qt.WindowModal)
            progress.setWindowTitle("ZT-PassFlow Converter")
            
            # Cargar todas las capas
            layers = []
            all_features = []
            merged_fields = None
            merged_crs = None
            geometry_type = None
            
            for i, input_file in enumerate(input_files):
                if progress.wasCanceled():
                    return
                
                file_name = os.path.basename(input_file)
                progress.setLabelText(f"Cargando {i+1}/{len(input_files)}: {file_name}")
                progress.setValue(i)
                
                layer = QgsVectorLayer(input_file, f"temp_{i}", "ogr")
                
                if not layer.isValid():
                    QMessageBox.warning(
                        None,
                        "Advertencia",
                        f"No se pudo cargar el archivo: {file_name}\nSe omitirá."
                    )
                    continue
                
                # Establecer CRS y tipo de geometría del primer archivo válido
                if merged_crs is None:
                    merged_crs = layer.crs()
                    geometry_type = layer.wkbType()
                    merged_fields = layer.fields()
                
                # Agregar features de esta capa
                for feature in layer.getFeatures():
                    all_features.append(feature)
                
                layers.append(layer)
            
            if not all_features:
                QMessageBox.critical(
                    None,
                    "Error",
                    "No se pudieron cargar features de ningún archivo."
                )
                progress.close()
                return
            
            # Crear capa temporal fusionada
            progress.setLabelText("Fusionando features...")
            progress.setValue(len(input_files))
            
            # Determinar tipo de geometría como string
            geom_type_str = "Point"
            if geometry_type == QgsWkbTypes.LineString or geometry_type == QgsWkbTypes.MultiLineString:
                geom_type_str = "LineString"
            elif geometry_type == QgsWkbTypes.Polygon or geometry_type == QgsWkbTypes.MultiPolygon:
                geom_type_str = "Polygon"
            
            # Crear capa temporal en memoria
            crs_string = merged_crs.authid() if merged_crs else "EPSG:4326"
            temp_layer = QgsVectorLayer(f"{geom_type_str}?crs={crs_string}", "merged", "memory")
            temp_provider = temp_layer.dataProvider()
            
            # Agregar campos
            temp_provider.addAttributes(merged_fields.toList())
            temp_layer.updateFields()
            
            # Agregar todos los features
            temp_provider.addFeatures(all_features)
            
            progress.close()
            
            # Convertir la capa fusionada
            success = self.convert_geojson_from_layer(
                temp_layer,
                output_dir,
                output_format,
                output_name,
                excluded_properties
            )
            
            if success:
                QMessageBox.information(
                    None,
                    "Éxito",
                    f"{len(input_files)} archivos fusionados exitosamente en {output_name}.\n"
                    f"Total de features: {len(all_features)}"
                )
            else:
                QMessageBox.critical(
                    None,
                    "Error",
                    "Error al convertir el archivo fusionado."
                )
                
        except Exception as e:
            QMessageBox.critical(
                None,
                "Error",
                f"Error durante la fusión: {str(e)}"
            )
    
    def convert_geojson(self, input_file, output_dir, output_format, output_name, excluded_properties=None):
        """Convierte un archivo GeoJSON al formato especificado
        
        :param input_file: Ruta del archivo GeoJSON de entrada
        :param output_dir: Directorio de salida
        :param output_format: Formato de salida (Shapefile, GeoPackage, KML)
        :param output_name: Nombre del archivo de salida
        :param excluded_properties: Lista de nombres de propiedades a excluir
        :return: True si la conversión fue exitosa, False en caso contrario
        """
        if excluded_properties is None:
            excluded_properties = []
        try:
            # Cargar la capa GeoJSON
            layer = QgsVectorLayer(input_file, "temp_layer", "ogr")
            
            if not layer.isValid():
                return False
            
            return self.convert_geojson_from_layer(
                layer,
                output_dir,
                output_format,
                output_name,
                excluded_properties
            )
                
        except Exception as e:
            print(f"Excepción durante la conversión: {str(e)}")
            return False
    
    def convert_geojson_from_layer(self, layer, output_dir, output_format, output_name, excluded_properties=None):
        """Convierte una capa QGIS al formato especificado
        
        :param layer: Capa QGIS a convertir
        :param output_dir: Directorio de salida
        :param output_format: Formato de salida
        :param output_name: Nombre del archivo de salida
        :param excluded_properties: Lista de propiedades a excluir
        :return: True si la conversión fue exitosa, False en caso contrario
        """
        if excluded_properties is None:
            excluded_properties = []
        
        try:
            if not layer.isValid():
                return False
            
            # Determinar la extensión y driver según el formato
            format_info = {
                'Shapefile': {'ext': '.shp', 'driver': 'ESRI Shapefile'},
                'GeoPackage': {'ext': '.gpkg', 'driver': 'GPKG'},
                'KML': {'ext': '.kml', 'driver': 'KML'}
            }
            
            if output_format not in format_info:
                return False
            
            ext = format_info[output_format]['ext']
            driver = format_info[output_format]['driver']
            
            # Construir la ruta de salida
            output_file = os.path.join(output_dir, output_name + ext)
            
            # Filtrar campos si hay propiedades excluidas
            fields_to_export = []
            if excluded_properties:
                # Obtener todos los campos de la capa
                all_fields = layer.fields()
                for field in all_fields:
                    if field.name() not in excluded_properties:
                        fields_to_export.append(all_fields.indexOf(field.name()))
            
            # Configurar opciones de escritura
            save_options = QgsVectorFileWriter.SaveVectorOptions()
            save_options.driverName = driver
            save_options.fileEncoding = "UTF-8"
            
            # Aplicar filtro de campos si hay propiedades excluidas
            if fields_to_export:
                save_options.attributes = fields_to_export
            
            # Escribir el archivo
            error = QgsVectorFileWriter.writeAsVectorFormatV3(
                layer,
                output_file,
                QgsProject.instance().transformContext(),
                save_options
            )
            
            if error[0] == QgsVectorFileWriter.NoError:
                # Agregar la capa al proyecto si el usuario lo desea
                output_layer = QgsVectorLayer(output_file, output_name, "ogr")
                if output_layer.isValid():
                    QgsProject.instance().addMapLayer(output_layer)
                return True
            else:
                print(f"Error al escribir: {error}")
                return False
                
        except Exception as e:
            print(f"Excepción durante la conversión: {str(e)}")
            return False
