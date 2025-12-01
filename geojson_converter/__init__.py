# -*- coding: utf-8 -*-
"""
ZT-PassFlow GeoJSON Converter Plugin

Desarrollado por Zoff.tech (https://zoff.tech)
Autor: Rodrigo Zoff (rodrigo@zoff.tech)

Convierte archivos GeoJSON de ZT-PassFlow a múltiples formatos
para análisis de transporte y movilidad urbana.
"""

def classFactory(iface):
    """Carga la clase GeoJSONConverter desde el archivo geojson_converter.py
    
    :param iface: Interfaz de QGIS (QgisInterface)
    :type iface: QgsInterface
    """
    from .geojson_converter import GeoJSONConverter
    return GeoJSONConverter(iface)
