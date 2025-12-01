#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Herramienta de Validación de Geometrías - ZT-PassFlow
Desarrollado por Zoff.tech (https://zoff.tech)

Verifica que los archivos GeoJSON y Shapefile tengan geometrías válidas.
Parte del ecosistema ZT-PassFlow para análisis de transporte.
"""

import json
import os
import sys
from pathlib import Path

try:
    from osgeo import ogr, osr
    HAS_GDAL = True
except ImportError:
    HAS_GDAL = False
    print("⚠️  GDAL no está instalado. Validación limitada a GeoJSON.")


class GeometryValidator:
    """Valida geometrías en archivos GeoJSON y Shapefile"""
    
    def __init__(self):
        self.results = {
            'valid': [],
            'warnings': [],
            'errors': []
        }
    
    def validate_geojson(self, file_path):
        """Valida un archivo GeoJSON
        
        :param file_path: Ruta al archivo GeoJSON
        :return: Dict con resultados de validación
        """
        print(f"\n{'='*60}")
        print(f"📄 Validando GeoJSON: {os.path.basename(file_path)}")
        print(f"{'='*60}")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Verificar estructura básica
            if data.get('type') != 'FeatureCollection':
                self.results['errors'].append(f"❌ No es un FeatureCollection válido")
                return self.results
            
            features = data.get('features', [])
            print(f"✅ Total de features: {len(features)}")
            
            # Estadísticas por tipo de geometría
            geom_types = {}
            point_count = 0
            line_count = 0
            polygon_count = 0
            invalid_count = 0
            degenerate_lines = []
            
            for i, feature in enumerate(features):
                geom = feature.get('geometry', {})
                geom_type = geom.get('type', 'Unknown')
                
                # Contar tipos
                geom_types[geom_type] = geom_types.get(geom_type, 0) + 1
                
                # Validar según tipo
                coords = geom.get('coordinates', [])
                
                if geom_type == 'Point':
                    point_count += 1
                    if len(coords) < 2:
                        invalid_count += 1
                        self.results['errors'].append(
                            f"❌ Feature {i}: Point sin coordenadas válidas"
                        )
                
                elif geom_type == 'LineString':
                    line_count += 1
                    if len(coords) < 2:
                        invalid_count += 1
                        degenerate_lines.append(i)
                        self.results['errors'].append(
                            f"❌ Feature {i}: LineString con menos de 2 puntos ({len(coords)} puntos)"
                        )
                    elif len(coords) == 2:
                        # Verificar si los dos puntos son idénticos
                        if coords[0] == coords[1]:
                            invalid_count += 1
                            degenerate_lines.append(i)
                            self.results['warnings'].append(
                                f"⚠️  Feature {i}: LineString con puntos duplicados (se verá como punto)"
                            )
                    else:
                        # Verificar si todos los puntos son iguales
                        unique_coords = set(tuple(c[:2]) for c in coords)
                        if len(unique_coords) == 1:
                            invalid_count += 1
                            degenerate_lines.append(i)
                            self.results['warnings'].append(
                                f"⚠️  Feature {i}: LineString con todos los puntos iguales (se verá como punto)"
                            )
                
                elif geom_type == 'Polygon':
                    polygon_count += 1
                    if not coords or len(coords[0]) < 4:
                        invalid_count += 1
                        self.results['errors'].append(
                            f"❌ Feature {i}: Polygon inválido"
                        )
                
                elif geom_type == 'MultiLineString':
                    for line in coords:
                        if len(line) < 2:
                            invalid_count += 1
                            self.results['errors'].append(
                                f"❌ Feature {i}: MultiLineString con línea degenerada"
                            )
            
            # Resumen
            print(f"\n📊 Tipos de Geometría:")
            for gtype, count in sorted(geom_types.items()):
                print(f"   • {gtype}: {count}")
            
            print(f"\n📈 Estadísticas:")
            print(f"   • Puntos: {point_count}")
            print(f"   • Líneas: {line_count}")
            print(f"   • Polígonos: {polygon_count}")
            
            if invalid_count > 0:
                print(f"\n⚠️  Geometrías problemáticas: {invalid_count}")
                if degenerate_lines:
                    print(f"   • Líneas degeneradas (se ven como puntos): {len(degenerate_lines)}")
                    print(f"   • Features afectados: {degenerate_lines[:10]}")
                    if len(degenerate_lines) > 10:
                        print(f"     ... y {len(degenerate_lines) - 10} más")
            else:
                print(f"\n✅ Todas las geometrías son válidas")
                self.results['valid'].append(f"✅ {os.path.basename(file_path)}: Todas las geometrías válidas")
            
            # Verificar propiedades
            if features:
                props = features[0].get('properties', {})
                print(f"\n🏷️  Propiedades (primer feature): {len(props)} campos")
                for key in list(props.keys())[:10]:
                    print(f"   • {key}")
                if len(props) > 10:
                    print(f"   ... y {len(props) - 10} más")
            
        except json.JSONDecodeError as e:
            self.results['errors'].append(f"❌ Error al parsear JSON: {str(e)}")
            print(f"❌ Error al parsear JSON: {str(e)}")
        except Exception as e:
            self.results['errors'].append(f"❌ Error: {str(e)}")
            print(f"❌ Error: {str(e)}")
        
        return self.results
    
    def validate_shapefile(self, file_path):
        """Valida un archivo Shapefile usando GDAL
        
        :param file_path: Ruta al archivo .shp
        :return: Dict con resultados de validación
        """
        if not HAS_GDAL:
            print("⚠️  GDAL no disponible. No se puede validar Shapefile.")
            return self.results
        
        print(f"\n{'='*60}")
        print(f"📄 Validando Shapefile: {os.path.basename(file_path)}")
        print(f"{'='*60}")
        
        try:
            # Abrir shapefile
            driver = ogr.GetDriverByName('ESRI Shapefile')
            datasource = driver.Open(file_path, 0)
            
            if datasource is None:
                self.results['errors'].append(f"❌ No se pudo abrir el Shapefile")
                print(f"❌ No se pudo abrir el Shapefile")
                return self.results
            
            layer = datasource.GetLayer()
            feature_count = layer.GetFeatureCount()
            
            print(f"✅ Total de features: {feature_count}")
            
            # Obtener tipo de geometría
            geom_type = layer.GetGeomType()
            geom_name = ogr.GeometryTypeToName(geom_type)
            print(f"📐 Tipo de geometría: {geom_name}")
            
            # Obtener CRS
            srs = layer.GetSpatialRef()
            if srs:
                print(f"🌍 Sistema de coordenadas: {srs.GetName()}")
                print(f"   EPSG: {srs.GetAuthorityCode(None) if srs.GetAuthorityCode(None) else 'No definido'}")
            
            # Validar cada feature
            invalid_count = 0
            degenerate_count = 0
            
            layer.ResetReading()
            for i, feature in enumerate(layer):
                geom = feature.GetGeometryRef()
                
                if geom is None:
                    invalid_count += 1
                    self.results['errors'].append(f"❌ Feature {i}: Sin geometría")
                    continue
                
                # Verificar si es válida
                if not geom.IsValid():
                    invalid_count += 1
                    self.results['errors'].append(f"❌ Feature {i}: Geometría inválida")
                
                # Para LineString, verificar longitud
                if geom.GetGeometryName() in ['LINESTRING', 'MULTILINESTRING']:
                    length = geom.Length()
                    if length == 0 or length < 0.0001:  # Muy corta
                        degenerate_count += 1
                        self.results['warnings'].append(
                            f"⚠️  Feature {i}: Línea muy corta o degenerada (longitud: {length:.10f})"
                        )
            
            # Obtener campos
            layer_defn = layer.GetLayerDefn()
            field_count = layer_defn.GetFieldCount()
            
            print(f"\n🏷️  Campos: {field_count}")
            for i in range(min(field_count, 10)):
                field_defn = layer_defn.GetFieldDefn(i)
                print(f"   • {field_defn.GetName()} ({field_defn.GetTypeName()})")
            if field_count > 10:
                print(f"   ... y {field_count - 10} más")
            
            # Resumen
            if invalid_count > 0:
                print(f"\n⚠️  Geometrías inválidas: {invalid_count}")
            if degenerate_count > 0:
                print(f"⚠️  Líneas degeneradas: {degenerate_count}")
            
            if invalid_count == 0 and degenerate_count == 0:
                print(f"\n✅ Todas las geometrías son válidas")
                self.results['valid'].append(f"✅ {os.path.basename(file_path)}: Todas las geometrías válidas")
            
            datasource = None
            
        except Exception as e:
            self.results['errors'].append(f"❌ Error: {str(e)}")
            print(f"❌ Error: {str(e)}")
        
        return self.results
    
    def validate_directory(self, directory):
        """Valida todos los archivos GeoJSON y Shapefile en un directorio
        
        :param directory: Ruta al directorio
        """
        print(f"\n{'#'*60}")
        print(f"🔍 VALIDANDO DIRECTORIO: {directory}")
        print(f"{'#'*60}")
        
        path = Path(directory)
        
        # Buscar archivos
        geojson_files = list(path.glob('*.geojson')) + list(path.glob('*.json'))
        shapefile_files = list(path.glob('*.shp'))
        
        print(f"\n📁 Archivos encontrados:")
        print(f"   • GeoJSON: {len(geojson_files)}")
        print(f"   • Shapefile: {len(shapefile_files)}")
        
        # Validar GeoJSON
        for geojson_file in geojson_files:
            self.validate_geojson(str(geojson_file))
        
        # Validar Shapefiles
        for shp_file in shapefile_files:
            self.validate_shapefile(str(shp_file))
        
        # Resumen final
        self.print_summary()
    
    def print_summary(self):
        """Imprime resumen de validación"""
        print(f"\n{'='*60}")
        print(f"📋 RESUMEN DE VALIDACIÓN")
        print(f"{'='*60}")
        
        if self.results['valid']:
            print(f"\n✅ Archivos válidos: {len(self.results['valid'])}")
            for msg in self.results['valid']:
                print(f"   {msg}")
        
        if self.results['warnings']:
            print(f"\n⚠️  Advertencias: {len(self.results['warnings'])}")
            for msg in self.results['warnings'][:10]:
                print(f"   {msg}")
            if len(self.results['warnings']) > 10:
                print(f"   ... y {len(self.results['warnings']) - 10} más")
        
        if self.results['errors']:
            print(f"\n❌ Errores: {len(self.results['errors'])}")
            for msg in self.results['errors'][:10]:
                print(f"   {msg}")
            if len(self.results['errors']) > 10:
                print(f"   ... y {len(self.results['errors']) - 10} más")
        
        if not self.results['errors'] and not self.results['warnings']:
            print(f"\n🎉 ¡Todos los archivos son válidos!")


def main():
    """Función principal"""
    # Banner
    print("""
╔═══════════════════════════════════════════════════════════╗
║  ZT-PassFlow - Herramienta de Validación de Geometrías   ║
║  Desarrollado por Zoff.tech                               ║
║  https://zoff.tech                                        ║
╚═══════════════════════════════════════════════════════════╝
    """)
    
    if len(sys.argv) < 2:
        print("Uso: python validate_geometries.py <archivo_o_directorio>")
        print("\nEjemplos:")
        print("  python validate_geometries.py archivo.geojson")
        print("  python validate_geometries.py archivo.shp")
        print("  python validate_geometries.py ./ejemplo")
        sys.exit(1)
    
    target = sys.argv[1]
    validator = GeometryValidator()
    
    if os.path.isdir(target):
        validator.validate_directory(target)
    elif target.endswith('.geojson') or target.endswith('.json'):
        validator.validate_geojson(target)
        validator.print_summary()
    elif target.endswith('.shp'):
        validator.validate_shapefile(target)
        validator.print_summary()
    else:
        print(f"❌ Formato no soportado: {target}")
        sys.exit(1)


if __name__ == '__main__':
    main()
