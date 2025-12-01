# -*- coding: utf-8 -*-
"""
ZT-PassFlow GeoJSON Converter Dialog - Interfaz de usuario

Desarrollado por Zoff.tech (https://zoff.tech)
Autor: Rodrigo Zoff (rodrigo@zoff.tech)
"""

from qgis.PyQt import QtWidgets, uic
from qgis.PyQt.QtWidgets import QDialog, QFileDialog, QMessageBox
from .config import PluginConfig
import os

# Cargar el archivo UI
FORM_CLASS, _ = uic.loadUiType(os.path.join(
    os.path.dirname(__file__), 'geojson_converter_dialog_base.ui'))


class GeoJSONConverterDialog(QDialog, FORM_CLASS):
    """Diálogo para el plugin ZT-PassFlow GeoJSON Converter"""
    
    def __init__(self, parent=None):
        """Constructor"""
        super(GeoJSONConverterDialog, self).__init__(parent)
        self.setupUi(self)
        
        # Variables para almacenar las selecciones
        self.input_files = []  # Cambiado a lista para múltiples archivos
        self.output_dir = None
        self.output_format = 'Shapefile'
        self.output_name = ''
        self.excluded_properties = []
        self.merge_files = False
        
        # Configuración
        self.config = PluginConfig()
        
        # Conectar botones
        self.btnInputFile.clicked.connect(self.select_input_file)
        self.btnOutputDir.clicked.connect(self.select_output_dir)
        self.btnResetDefaults.clicked.connect(self.reset_to_defaults)
        
        # Conectar combo box
        self.cmbFormat.currentTextChanged.connect(self.format_changed)
        
        # Conectar campo de nombre
        self.txtOutputName.textChanged.connect(self.name_changed)
        
        # Conectar checkbox de fusión
        self.chkMergeFiles.stateChanged.connect(self.merge_changed)
        
        # Cargar propiedades excluidas por defecto
        self.load_excluded_properties()
        
    def select_input_file(self):
        """Abre un diálogo para seleccionar uno o múltiples archivos GeoJSON"""
        filenames, _ = QFileDialog.getOpenFileNames(
            self,
            "Seleccionar archivo(s) GeoJSON",
            "",
            "GeoJSON Files (*.geojson *.json);;All Files (*)"
        )
        if filenames:
            self.input_files = filenames
            
            # Mostrar cantidad de archivos seleccionados
            if len(filenames) == 1:
                self.txtInputFile.setText(filenames[0])
                # Sugerir nombre de salida basado en el archivo de entrada
                if not self.output_name:
                    base_name = os.path.splitext(os.path.basename(filenames[0]))[0]
                    self.txtOutputName.setText(base_name)
            else:
                self.txtInputFile.setText(f"{len(filenames)} archivos seleccionados")
                # Limpiar nombre de salida para conversión por lotes
                self.txtOutputName.clear()
    
    def select_output_dir(self):
        """Abre un diálogo para seleccionar el directorio de salida"""
        dirname = QFileDialog.getExistingDirectory(
            self,
            "Seleccionar directorio de salida",
            ""
        )
        if dirname:
            self.output_dir = dirname
            self.txtOutputDir.setText(dirname)
    
    def format_changed(self, text):
        """Actualiza el formato de salida seleccionado"""
        self.output_format = text
    
    def name_changed(self, text):
        """Actualiza el nombre del archivo de salida"""
        self.output_name = text
    
    def merge_changed(self, state):
        """Maneja el cambio en la opción de fusionar archivos"""
        # Habilitar/deshabilitar campo de nombre según la opción
        is_merge = (state == 2)  # Qt.Checked = 2
        
        # Si se activa fusión y hay múltiples archivos, sugerir nombre
        if is_merge and len(self.input_files) > 1 and not self.output_name:
            self.txtOutputName.setText("archivos_fusionados")
        elif not is_merge and len(self.input_files) > 1:
            self.txtOutputName.clear()
    
    def load_excluded_properties(self):
        """Carga las propiedades excluidas desde la configuración"""
        excluded = self.config.get_excluded_properties()
        self.txtExcludedProperties.setPlainText('\n'.join(excluded))
    
    def reset_to_defaults(self):
        """Restaura las propiedades excluidas a los valores por defecto"""
        self.config.reset_to_defaults()
        self.load_excluded_properties()
        QMessageBox.information(
            self,
            "Configuración restaurada",
            "Se han restaurado las propiedades excluidas por defecto."
        )
    
    def get_excluded_properties_list(self):
        """Obtiene la lista de propiedades excluidas del campo de texto
        
        :return: Lista de nombres de propiedades
        :rtype: list
        """
        text = self.txtExcludedProperties.toPlainText()
        properties = [line.strip() for line in text.split('\n') if line.strip()]
        return properties
    
    def accept(self):
        """Override del método accept para guardar configuración si es necesario"""
        # Obtener propiedades excluidas
        self.excluded_properties = self.get_excluded_properties_list()
        
        # Obtener opción de fusión
        self.merge_files = self.chkMergeFiles.isChecked()
        
        # Validar que si se fusionan archivos, haya un nombre de salida
        if self.merge_files and len(self.input_files) > 1 and not self.output_name:
            QMessageBox.warning(
                self,
                "Nombre requerido",
                "Debe especificar un nombre de salida para fusionar múltiples archivos."
            )
            return
        
        # Guardar como configuración por defecto si está marcado
        if self.chkSaveAsDefault.isChecked():
            self.config.save_excluded_properties(self.excluded_properties)
        
        # Llamar al accept original
        super(GeoJSONConverterDialog, self).accept()
