import pandas as pd
import numpy as np
import io
from datetime import datetime

class TableGenerator:
    """Clase para generar tablas dinámicas con formato y colores"""
    
    def __init__(self, data, data_analyzer):
        self.data = data
        self.data_analyzer = data_analyzer
        self.column_types = data_analyzer.get_column_types()
        
        # Color scheme for different data types
        self.color_scheme = {
            'numeric': '#e8f4f8',      # Light blue
            'categorical': '#f0f8e8',   # Light green
            'datetime': '#f8f0e8',      # Light orange
            'index': '#f5f5f5',        # Light gray
            'header': '#d4dde4'        # Medium gray
        }
    
    def create_pivot_table(self, index_cols, value_cols, aggfunc='sum', columns_col=None):
        """Crea una tabla dinámica basada en los parámetros especificados"""
        try:
            # Validate inputs
            if not index_cols:
                raise ValueError("Se debe especificar al menos una columna de índice")
            
            if not value_cols:
                raise ValueError("Se debe especificar al menos una columna de valores")
            
            # Check if all columns exist
            all_cols = index_cols + value_cols
            if columns_col:
                all_cols.append(columns_col)
            
            missing_cols = [col for col in all_cols if col not in self.data.columns]
            if missing_cols:
                raise ValueError(f"Columnas no encontradas: {missing_cols}")
            
            # Create pivot table
            if columns_col:
                pivot_table = pd.pivot_table(
                    self.data,
                    index=index_cols,
                    values=value_cols,
                    columns=columns_col,
                    aggfunc=aggfunc,
                    fill_value=0
                )
            else:
                # Group by index columns and aggregate
                if len(index_cols) == 1:
                    pivot_table = self.data.groupby(index_cols[0])[value_cols].agg(aggfunc)
                else:
                    pivot_table = self.data.groupby(index_cols)[value_cols].agg(aggfunc)
            
            # Reset index to make it easier to work with
            if isinstance(pivot_table.index, pd.MultiIndex):
                pivot_table = pivot_table.reset_index()
            elif len(index_cols) == 1:
                pivot_table = pivot_table.reset_index()
            
            # Round numeric values for better display
            numeric_columns = pivot_table.select_dtypes(include=[np.number]).columns
            pivot_table[numeric_columns] = pivot_table[numeric_columns].round(2)
            
            return pivot_table
            
        except Exception as e:
            print(f"Error creating pivot table: {str(e)}")
            return None
    
    def apply_color_coding(self, table):
        """Aplica codificación de colores a la tabla basada en los tipos de datos"""
        if table is None or table.empty:
            return None
        
        def highlight_cells(val, col_name):
            """Función para aplicar colores basados en el tipo de columna"""
            if col_name in self.column_types['numeric']:
                return f'background-color: {self.color_scheme["numeric"]}'
            elif col_name in self.column_types['categorical']:
                return f'background-color: {self.color_scheme["categorical"]}'
            elif col_name in self.column_types['datetime']:
                return f'background-color: {self.color_scheme["datetime"]}'
            else:
                return f'background-color: {self.color_scheme["index"]}'
        
        # Apply styling
        styled_table = table.style.apply(
            lambda x: [highlight_cells(val, x.name) for val in x], 
            axis=0
        )
        
        # Format numeric columns
        numeric_cols = table.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            format_dict = {col: '{:,.2f}' for col in numeric_cols}
            styled_table = styled_table.format(format_dict)
        
        # Add header styling
        styled_table = styled_table.set_table_styles([
            {
                'selector': 'thead th',
                'props': [
                    ('background-color', self.color_scheme['header']),
                    ('color', 'black'),
                    ('font-weight', 'bold'),
                    ('text-align', 'center'),
                    ('border', '1px solid #ddd')
                ]
            },
            {
                'selector': 'td',
                'props': [
                    ('text-align', 'center'),
                    ('border', '1px solid #ddd'),
                    ('padding', '8px')
                ]
            },
            {
                'selector': 'table',
                'props': [
                    ('border-collapse', 'collapse'),
                    ('margin', '25px 0'),
                    ('font-size', '0.9em'),
                    ('font-family', 'sans-serif'),
                    ('min-width', '400px'),
                    ('border-radius', '5px 5px 0 0'),
                    ('overflow', 'hidden')
                ]
            }
        ])
        
        return styled_table
    
    def create_summary_table(self, table):
        """Crea una tabla resumen con estadísticas básicas"""
        if table is None or table.empty:
            return None
        
        numeric_cols = table.select_dtypes(include=[np.number]).columns
        
        if len(numeric_cols) == 0:
            return None
        
        summary_data = []
        
        for col in numeric_cols:
            col_data = table[col]
            summary_data.append({
                'Columna': col,
                'Suma': col_data.sum(),
                'Promedio': col_data.mean(),
                'Mínimo': col_data.min(),
                'Máximo': col_data.max(),
                'Desviación Estándar': col_data.std(),
                'Conteo': col_data.count()
            })
        
        summary_df = pd.DataFrame(summary_data)
        
        # Round numeric values
        numeric_summary_cols = summary_df.select_dtypes(include=[np.number]).columns
        summary_df[numeric_summary_cols] = summary_df[numeric_summary_cols].round(3)
        
        return summary_df
    
    def to_csv(self, table):
        """Convierte la tabla a formato CSV para descarga"""
        if table is None:
            return ""
        
        # If it's a styled table, get the data
        if hasattr(table, 'data'):
            data_to_export = table.data
        else:
            data_to_export = table
        
        return data_to_export.to_csv(index=False, encoding='utf-8')
    
    def to_excel(self, table, include_summary=True):
        """Convierte la tabla a formato Excel para descarga"""
        if table is None:
            return b""
        
        # If it's a styled table, get the data
        if hasattr(table, 'data'):
            data_to_export = table.data
        else:
            data_to_export = table
        
        output = io.BytesIO()
        
        try:
            import xlsxwriter
        except ImportError:
            # Fallback to openpyxl if xlsxwriter is not available
            with pd.ExcelWriter(output, engine='openpyxl') as writer:
                data_to_export.to_excel(writer, sheet_name='Tabla_Dinamica', index=False)
                if include_summary:
                    summary_table = self.create_summary_table(data_to_export)
                    if summary_table is not None:
                        summary_table.to_excel(writer, sheet_name='Resumen', index=False)
            output.seek(0)
            return output.getvalue()
        
        with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
            # Write main table
            data_to_export.to_excel(writer, sheet_name='Tabla_Dinamica', index=False)
            
            # Add summary if requested
            if include_summary:
                summary_table = self.create_summary_table(data_to_export)
                if summary_table is not None:
                    summary_table.to_excel(writer, sheet_name='Resumen', index=False)
            
            # Add data info sheet
            info_data = {
                'Información': [
                    'Fecha de generación',
                    'Número de filas',
                    'Número de columnas',
                    'Columnas numéricas',
                    'Columnas categóricas',
                    'Columnas de fecha'
                ],
                'Valor': [
                    datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                    len(data_to_export),
                    len(data_to_export.columns),
                    ', '.join(self.column_types['numeric']),
                    ', '.join(self.column_types['categorical']),
                    ', '.join(self.column_types['datetime'])
                ]
            }
            
            info_df = pd.DataFrame(info_data)
            info_df.to_excel(writer, sheet_name='Información', index=False)
            
            # Format the main sheet
            workbook = writer.book
            worksheet = writer.sheets['Tabla_Dinamica']
            
            # Add formats for different data types
            numeric_format = workbook.add_format({
                'bg_color': '#e8f4f8',
                'num_format': '#,##0.00',
                'align': 'center'
            })
            
            categorical_format = workbook.add_format({
                'bg_color': '#f0f8e8',
                'align': 'center'
            })
            
            header_format = workbook.add_format({
                'bg_color': '#d4dde4',
                'bold': True,
                'align': 'center',
                'border': 1
            })
            
            # Apply header format
            for col_num, value in enumerate(data_to_export.columns.values):
                worksheet.write(0, col_num, value, header_format)
            
            # Apply data formats
            for col_num, col_name in enumerate(data_to_export.columns):
                if col_name in self.column_types['numeric']:
                    worksheet.set_column(col_num, col_num, 15, numeric_format)
                else:
                    worksheet.set_column(col_num, col_num, 15, categorical_format)
        
        output.seek(0)
        return output.getvalue()
    
    def get_table_metadata(self, table):
        """Retorna metadatos de la tabla generada"""
        if table is None:
            return {}
        
        # If it's a styled table, get the data
        if hasattr(table, 'data'):
            data_to_analyze = table.data
        else:
            data_to_analyze = table
        
        numeric_cols = data_to_analyze.select_dtypes(include=[np.number]).columns
        categorical_cols = data_to_analyze.select_dtypes(include=['object']).columns
        
        metadata = {
            'shape': data_to_analyze.shape,
            'numeric_columns': list(numeric_cols),
            'categorical_columns': list(categorical_cols),
            'memory_usage': data_to_analyze.memory_usage(deep=True).sum(),
            'missing_values': data_to_analyze.isnull().sum().sum(),
            'creation_time': datetime.now().isoformat()
        }
        
        if len(numeric_cols) > 0:
            metadata['numeric_summary'] = {
                'total_sum': data_to_analyze[numeric_cols].sum().sum(),
                'mean_values': data_to_analyze[numeric_cols].mean().to_dict(),
                'max_values': data_to_analyze[numeric_cols].max().to_dict(),
                'min_values': data_to_analyze[numeric_cols].min().to_dict()
            }
        
        return metadata
