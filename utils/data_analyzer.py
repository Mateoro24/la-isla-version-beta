import pandas as pd
import numpy as np
from datetime import datetime

class DataAnalyzer:
    """Clase para analizar y detectar tipos de datos en un DataFrame"""
    
    def __init__(self, data):
        self.data = data
        self.column_types = self._detect_column_types()
    
    def _detect_column_types(self):
        """Detecta automáticamente los tipos de datos de las columnas"""
        types = {
            'numeric': [],
            'categorical': [],
            'datetime': []
        }
        
        for column in self.data.columns:
            col_data = self.data[column].dropna()
            
            if len(col_data) == 0:
                continue
            
            # Check for datetime
            if self._is_datetime_column(col_data):
                types['datetime'].append(column)
            # Check for numeric
            elif self._is_numeric_column(col_data):
                types['numeric'].append(column)
            # Default to categorical
            else:
                types['categorical'].append(column)
        
        return types
    
    def _is_numeric_column(self, col_data):
        """Determina si una columna es numérica"""
        try:
            # Try to convert to numeric
            pd.to_numeric(col_data, errors='raise')
            return True
        except (ValueError, TypeError):
            return False
    
    def _is_datetime_column(self, col_data):
        """Determina si una columna contiene fechas"""
        if col_data.dtype == 'datetime64[ns]':
            return True
        
        # Try to parse as datetime
        try:
            sample_size = min(100, len(col_data))
            sample_data = col_data.sample(sample_size) if len(col_data) > sample_size else col_data
            
            parsed_count = 0
            for value in sample_data:
                try:
                    pd.to_datetime(str(value))
                    parsed_count += 1
                except:
                    continue
            
            # If more than 70% can be parsed as dates, consider it a date column
            return (parsed_count / sample_size) > 0.7
        except:
            return False
    
    def get_column_types(self):
        """Retorna los tipos de columnas detectados"""
        return self.column_types
    
    def get_data_summary(self):
        """Retorna un resumen estadístico de los datos"""
        summary = {
            'shape': self.data.shape,
            'missing_values': self.data.isnull().sum().to_dict(),
            'data_types': self.data.dtypes.to_dict()
        }
        
        # Add statistics for numeric columns
        if self.column_types['numeric']:
            numeric_data = self.data[self.column_types['numeric']]
            summary['numeric_stats'] = numeric_data.describe().to_dict()
        
        # Add value counts for categorical columns
        if self.column_types['categorical']:
            summary['categorical_stats'] = {}
            for col in self.column_types['categorical']:
                if len(self.data[col].unique()) <= 50:  # Only for columns with reasonable number of unique values
                    summary['categorical_stats'][col] = self.data[col].value_counts().head(10).to_dict()
        
        return summary
    
    def validate_columns_for_analysis(self, x_column, y_column, chart_type):
        """Valida si las columnas seleccionadas son apropiadas para el tipo de gráfico"""
        errors = []
        
        if x_column not in self.data.columns:
            errors.append(f"Columna X '{x_column}' no encontrada en los datos")
        
        if y_column not in self.data.columns:
            errors.append(f"Columna Y '{y_column}' no encontrada en los datos")
        
        if not errors:
            x_type = self._get_column_type(x_column)
            y_type = self._get_column_type(y_column)
            
            # Validate based on chart type
            if chart_type in ['bar', 'line']:
                if x_type not in ['categorical', 'datetime'] and chart_type == 'bar':
                    errors.append("Para gráficos de barras, la columna X debe ser categórica")
                if y_type != 'numeric':
                    errors.append(f"Para gráficos de {chart_type}, la columna Y debe ser numérica")
            
            elif chart_type == 'scatter':
                if x_type != 'numeric' or y_type != 'numeric':
                    errors.append("Para gráficos de dispersión, ambas columnas deben ser numéricas")
            
            elif chart_type == 'histogram':
                if y_type != 'numeric':
                    errors.append("Para histogramas, la columna debe ser numérica")
        
        return errors
    
    def _get_column_type(self, column):
        """Retorna el tipo de una columna específica"""
        if column in self.column_types['numeric']:
            return 'numeric'
        elif column in self.column_types['categorical']:
            return 'categorical'
        elif column in self.column_types['datetime']:
            return 'datetime'
        else:
            return 'unknown'
    
    def get_column_recommendations(self, chart_type):
        """Sugiere columnas apropiadas para un tipo de gráfico específico"""
        recommendations = {
            'x_columns': [],
            'y_columns': []
        }
        
        if chart_type in ['bar', 'line']:
            recommendations['x_columns'] = self.column_types['categorical'] + self.column_types['datetime']
            recommendations['y_columns'] = self.column_types['numeric']
        
        elif chart_type == 'scatter':
            recommendations['x_columns'] = self.column_types['numeric']
            recommendations['y_columns'] = self.column_types['numeric']
        
        elif chart_type == 'histogram':
            recommendations['x_columns'] = self.column_types['numeric']
            recommendations['y_columns'] = []
        
        elif chart_type == 'box':
            recommendations['x_columns'] = self.column_types['categorical']
            recommendations['y_columns'] = self.column_types['numeric']
        
        return recommendations
