# -*- coding: utf-8 -*-
"""
Configuración del plugin ZT-PassFlow GeoJSON Converter

Desarrollado por Zoff.tech (https://zoff.tech)
Maneja las propiedades excluidas por defecto
"""

from qgis.PyQt.QtCore import QSettings
import json


class PluginConfig:
    """Maneja la configuración persistente del plugin"""
    
    # Propiedades excluidas por defecto (pueden ser modificadas por el usuario)
    DEFAULT_EXCLUDED_PROPERTIES = [
        '_id',
        'internal_id',
        'temp_field',
        'metadata',
        'raw_data'
    ]
    
    def __init__(self):
        """Constructor"""
        self.settings = QSettings('Zoff.tech', 'ZTPassFlowConverter')
        
    def get_excluded_properties(self):
        """Obtiene la lista de propiedades excluidas guardadas
        
        :return: Lista de nombres de propiedades a excluir
        :rtype: list
        """
        # Intentar cargar desde configuración guardada
        saved = self.settings.value('excluded_properties', None)
        
        if saved:
            try:
                return json.loads(saved)
            except:
                pass
        
        # Si no hay configuración guardada, usar valores por defecto
        return self.DEFAULT_EXCLUDED_PROPERTIES.copy()
    
    def save_excluded_properties(self, properties):
        """Guarda la lista de propiedades excluidas
        
        :param properties: Lista de nombres de propiedades a excluir
        :type properties: list
        """
        self.settings.setValue('excluded_properties', json.dumps(properties))
    
    def reset_to_defaults(self):
        """Resetea la configuración a los valores por defecto"""
        self.save_excluded_properties(self.DEFAULT_EXCLUDED_PROPERTIES)
    
    def add_excluded_property(self, property_name):
        """Agrega una propiedad a la lista de excluidas
        
        :param property_name: Nombre de la propiedad a excluir
        :type property_name: str
        """
        excluded = self.get_excluded_properties()
        if property_name not in excluded:
            excluded.append(property_name)
            self.save_excluded_properties(excluded)
    
    def remove_excluded_property(self, property_name):
        """Remueve una propiedad de la lista de excluidas
        
        :param property_name: Nombre de la propiedad a incluir
        :type property_name: str
        """
        excluded = self.get_excluded_properties()
        if property_name in excluded:
            excluded.remove(property_name)
            self.save_excluded_properties(excluded)
