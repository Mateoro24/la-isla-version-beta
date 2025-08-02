import pandas as pd
import numpy as np
from datetime import datetime

class DataCleaner:
    """Clase para limpiar y preprocesar datos con valores faltantes"""
    
    def __init__(self, data, data_analyzer):
        self.data = data.copy()
        self.original_data = data.copy()
        self.data_analyzer = data_analyzer
        self.column_types = data_analyzer.get_column_types()
        self.cleaning_log = []
    
    def detect_missing_data(self):
        """Detecta y analiza los datos faltantes en el DataFrame"""
        missing_info = {}
        
        for column in self.data.columns:
            missing_count = self.data[column].isnull().sum()
            total_count = len(self.data)
            missing_percentage = (missing_count / total_count) * 100
            
            missing_info[column] = {
                'missing_count': missing_count,
                'total_count': total_count,
                'missing_percentage': missing_percentage,
                'data_type': self._get_column_type(column)
            }
        
        return missing_info
    
    def _get_column_type(self, column):
        """Determina el tipo de una columna específica"""
        if column in self.column_types['numeric']:
            return 'numeric'
        elif column in self.column_types['categorical']:
            return 'categorical'
        elif column in self.column_types['datetime']:
            return 'datetime'
        else:
            return 'unknown'
    
    def clean_missing_values(self, column, method='auto', custom_value=None):
        """Limpia valores faltantes usando diferentes métodos"""
        if column not in self.data.columns:
            raise ValueError(f"Columna '{column}' no encontrada")
        
        original_missing = self.data[column].isnull().sum()
        column_type = self._get_column_type(column)
        
        if method == 'auto':
            method = self._suggest_cleaning_method(column, column_type)
        
        # Aplicar método de limpieza
        if method == 'drop':
            self.data = self.data.dropna(subset=[column])
            self.cleaning_log.append(f"Eliminadas {original_missing} filas con valores faltantes en '{column}'")
        
        elif method == 'mean' and column_type == 'numeric':
            mean_value = self.data[column].mean()
            self.data[column] = self.data[column].fillna(mean_value)
            self.cleaning_log.append(f"Valores faltantes en '{column}' reemplazados con la media: {mean_value:.2f}")
        
        elif method == 'median' and column_type == 'numeric':
            median_value = self.data[column].median()
            self.data[column] = self.data[column].fillna(median_value)
            self.cleaning_log.append(f"Valores faltantes en '{column}' reemplazados con la mediana: {median_value:.2f}")
        
        elif method == 'mode':
            mode_value = self.data[column].mode()
            if len(mode_value) > 0:
                self.data[column] = self.data[column].fillna(mode_value[0])
                self.cleaning_log.append(f"Valores faltantes en '{column}' reemplazados con la moda: {mode_value[0]}")
        
        elif method == 'forward_fill':
            self.data[column] = self.data[column].fillna(method='ffill')
            self.cleaning_log.append(f"Valores faltantes en '{column}' rellenados hacia adelante")
        
        elif method == 'backward_fill':
            self.data[column] = self.data[column].fillna(method='bfill')
            self.cleaning_log.append(f"Valores faltantes en '{column}' rellenados hacia atrás")
        
        elif method == 'interpolate' and column_type == 'numeric':
            self.data[column] = self.data[column].interpolate()
            self.cleaning_log.append(f"Valores faltantes en '{column}' interpolados")
        
        elif method == 'custom' and custom_value is not None:
            self.data[column] = self.data[column].fillna(custom_value)
            self.cleaning_log.append(f"Valores faltantes en '{column}' reemplazados con valor personalizado: {custom_value}")
        
        elif method == 'zero':
            self.data[column] = self.data[column].fillna(0)
            self.cleaning_log.append(f"Valores faltantes en '{column}' reemplazados con 0")
        
        else:
            raise ValueError(f"Método de limpieza '{method}' no válido para columna tipo '{column_type}'")
        
        return self.data[column].isnull().sum()
    
    def _suggest_cleaning_method(self, column, column_type):
        """Sugiere el mejor método de limpieza basado en el tipo de datos y patrón de valores faltantes"""
        missing_percentage = (self.data[column].isnull().sum() / len(self.data)) * 100
        
        if missing_percentage > 50:
            return 'drop'  # Eliminar columna si más del 50% son valores faltantes
        
        if column_type == 'numeric':
            # Para datos numéricos, usar mediana si hay outliers, sino media
            if self._has_outliers(column):
                return 'median'
            else:
                return 'mean'
        
        elif column_type == 'categorical':
            return 'mode'  # Usar moda para datos categóricos
        
        elif column_type == 'datetime':
            return 'forward_fill'  # Rellenar hacia adelante para fechas
        
        else:
            return 'mode'  # Por defecto usar moda
    
    def _has_outliers(self, column):
        """Detecta si una columna numérica tiene outliers significativos"""
        if self._get_column_type(column) != 'numeric':
            return False
        
        Q1 = self.data[column].quantile(0.25)
        Q3 = self.data[column].quantile(0.75)
        IQR = Q3 - Q1
        
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers = self.data[(self.data[column] < lower_bound) | (self.data[column] > upper_bound)]
        
        return len(outliers) > 0
    
    def get_cleaning_suggestions(self):
        """Retorna sugerencias de limpieza para todas las columnas con valores faltantes"""
        missing_info = self.detect_missing_data()
        suggestions = {}
        
        for column, info in missing_info.items():
            if info['missing_count'] > 0:
                suggested_method = self._suggest_cleaning_method(column, info['data_type'])
                suggestions[column] = {
                    'missing_count': info['missing_count'],
                    'missing_percentage': info['missing_percentage'],
                    'data_type': info['data_type'],
                    'suggested_method': suggested_method,
                    'available_methods': self._get_available_methods(info['data_type'])
                }
        
        return suggestions
    
    def _get_available_methods(self, data_type):
        """Retorna los métodos de limpieza disponibles para un tipo de dato"""
        base_methods = ['drop', 'custom', 'zero']
        
        if data_type == 'numeric':
            return base_methods + ['mean', 'median', 'interpolate', 'forward_fill', 'backward_fill']
        elif data_type == 'categorical':
            return base_methods + ['mode', 'forward_fill', 'backward_fill']
        elif data_type == 'datetime':
            return base_methods + ['forward_fill', 'backward_fill', 'interpolate']
        else:
            return base_methods + ['mode', 'forward_fill', 'backward_fill']
    
    def remove_duplicates(self, subset=None, keep='first'):
        """Elimina filas duplicadas"""
        original_count = len(self.data)
        self.data = self.data.drop_duplicates(subset=subset, keep=keep)
        removed_count = original_count - len(self.data)
        
        if removed_count > 0:
            self.cleaning_log.append(f"Eliminadas {removed_count} filas duplicadas")
        
        return removed_count
    
    def detect_outliers(self, column, method='iqr'):
        """Detecta outliers en una columna numérica"""
        if self._get_column_type(column) != 'numeric':
            raise ValueError(f"La columna '{column}' debe ser numérica para detectar outliers")
        
        if method == 'iqr':
            Q1 = self.data[column].quantile(0.25)
            Q3 = self.data[column].quantile(0.75)
            IQR = Q3 - Q1
            
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            
            outliers = self.data[(self.data[column] < lower_bound) | (self.data[column] > upper_bound)]
            
        elif method == 'zscore':
            z_scores = np.abs((self.data[column] - self.data[column].mean()) / self.data[column].std())
            outliers = self.data[z_scores > 3]
        
        else:
            raise ValueError(f"Método '{method}' no soportado")
        
        return outliers
    
    def remove_outliers(self, column, method='iqr'):
        """Elimina outliers de una columna"""
        outliers = self.detect_outliers(column, method)
        original_count = len(self.data)
        
        self.data = self.data.drop(outliers.index)
        removed_count = original_count - len(self.data)
        
        if removed_count > 0:
            self.cleaning_log.append(f"Eliminados {removed_count} outliers de la columna '{column}' usando método {method}")
        
        return removed_count
    
    def reset_data(self):
        """Resetea los datos a su estado original"""
        self.data = self.original_data.copy()
        self.cleaning_log = []
        return "Datos reseteados al estado original"
    
    def get_cleaning_summary(self):
        """Retorna un resumen de todas las operaciones de limpieza realizadas"""
        return {
            'original_shape': self.original_data.shape,
            'current_shape': self.data.shape,
            'operations_performed': len(self.cleaning_log),
            'cleaning_log': self.cleaning_log,
            'data_quality_improvement': self._calculate_quality_improvement()
        }
    
    def _calculate_quality_improvement(self):
        """Calcula la mejora en la calidad de los datos"""
        original_missing = self.original_data.isnull().sum().sum()
        current_missing = self.data.isnull().sum().sum()
        
        original_total = self.original_data.shape[0] * self.original_data.shape[1]
        current_total = self.data.shape[0] * self.data.shape[1]
        
        if original_total == 0:
            return 0
        
        original_completeness = ((original_total - original_missing) / original_total) * 100
        current_completeness = ((current_total - current_missing) / current_total) * 100 if current_total > 0 else 0
        
        return {
            'original_completeness': original_completeness,
            'current_completeness': current_completeness,
            'improvement': current_completeness - original_completeness
        }