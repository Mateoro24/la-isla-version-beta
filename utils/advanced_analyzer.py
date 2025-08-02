import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

try:
    from scipy import stats
    SCIPY_AVAILABLE = True
except ImportError:
    SCIPY_AVAILABLE = False
    # Mock stats for missing functions if scipy not available
    class MockStats:
        @staticmethod
        def skew(data):
            return 0.0
        @staticmethod  
        def kurtosis(data):
            return 0.0
        @staticmethod
        def pearsonr(x, y):
            return (0.0, 1.0)
        @staticmethod
        def f_oneway(*args):
            return (0.0, 1.0)
        @staticmethod
        def chi2_contingency(table):
            return (0.0, 1.0, 1, None)
        @staticmethod
        def linregress(x, y):
            return (0.0, 0.0, 0.0, 1.0, 0.0)
    
    if not SCIPY_AVAILABLE:
        stats = MockStats()

class AdvancedAnalyzer:
    """Clase para análisis avanzado de datos con múltiples columnas"""
    
    def __init__(self, data, data_analyzer):
        self.data = data
        self.data_analyzer = data_analyzer
        self.column_types = data_analyzer.get_column_types()
    
    def correlation_analysis(self, columns=None, method='pearson'):
        """Realiza análisis de correlación entre columnas numéricas"""
        if columns is None:
            columns = self.column_types['numeric']
        
        if len(columns) < 2:
            raise ValueError("Se necesitan al menos 2 columnas numéricas para análisis de correlación")
        
        correlation_matrix = self.data[columns].corr(method=method)
        
        # Encontrar correlaciones fuertes
        strong_correlations = []
        for i in range(len(correlation_matrix.columns)):
            for j in range(i+1, len(correlation_matrix.columns)):
                col1 = correlation_matrix.columns[i]
                col2 = correlation_matrix.columns[j]
                corr_value = correlation_matrix.iloc[i, j]
                
                if abs(corr_value) > 0.7:  # Correlación fuerte
                    strong_correlations.append({
                        'column1': col1,
                        'column2': col2,
                        'correlation': corr_value,
                        'strength': 'Fuerte' if abs(corr_value) > 0.8 else 'Moderada'
                    })
        
        return {
            'correlation_matrix': correlation_matrix,
            'strong_correlations': strong_correlations,
            'analysis_summary': {
                'total_pairs': len(columns) * (len(columns) - 1) // 2,
                'strong_pairs': len(strong_correlations),
                'average_correlation': correlation_matrix.values[np.triu_indices_from(correlation_matrix.values, k=1)].mean()
            }
        }
    
    def statistical_summary(self, columns=None):
        """Genera resumen estadístico detallado"""
        if columns is None:
            columns = self.data.columns.tolist()
        
        summary = {}
        
        for column in columns:
            col_data = self.data[column].dropna()
            col_type = self._get_column_type(column)
            
            if col_type == 'numeric':
                summary[column] = {
                    'type': 'numeric',
                    'count': len(col_data),
                    'missing': self.data[column].isnull().sum(),
                    'mean': col_data.mean(),
                    'median': col_data.median(),
                    'std': col_data.std(),
                    'min': col_data.min(),
                    'max': col_data.max(),
                    'q25': col_data.quantile(0.25),
                    'q75': col_data.quantile(0.75),
                    'skewness': stats.skew(col_data),
                    'kurtosis': stats.kurtosis(col_data),
                    'outliers_count': self._count_outliers(col_data)
                }
            
            elif col_type == 'categorical':
                value_counts = col_data.value_counts()
                summary[column] = {
                    'type': 'categorical',
                    'count': len(col_data),
                    'missing': self.data[column].isnull().sum(),
                    'unique_values': col_data.nunique(),
                    'most_frequent': value_counts.index[0] if len(value_counts) > 0 else None,
                    'most_frequent_count': value_counts.iloc[0] if len(value_counts) > 0 else 0,
                    'entropy': self._calculate_entropy(value_counts),
                    'top_5_values': value_counts.head(5).to_dict()
                }
            
            elif col_type == 'datetime':
                summary[column] = {
                    'type': 'datetime',
                    'count': len(col_data),
                    'missing': self.data[column].isnull().sum(),
                    'min_date': col_data.min(),
                    'max_date': col_data.max(),
                    'date_range_days': (col_data.max() - col_data.min()).days if len(col_data) > 0 else 0
                }
        
        return summary
    
    def _get_column_type(self, column):
        """Determina el tipo de una columna"""
        if column in self.column_types['numeric']:
            return 'numeric'
        elif column in self.column_types['categorical']:
            return 'categorical'
        elif column in self.column_types['datetime']:
            return 'datetime'
        else:
            return 'unknown'
    
    def _count_outliers(self, data):
        """Cuenta outliers usando el método IQR"""
        Q1 = data.quantile(0.25)
        Q3 = data.quantile(0.75)
        IQR = Q3 - Q1
        
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        
        outliers = data[(data < lower_bound) | (data > upper_bound)]
        return len(outliers)
    
    def _calculate_entropy(self, value_counts):
        """Calcula la entropía de una distribución categórica"""
        probabilities = value_counts / value_counts.sum()
        entropy = -np.sum(probabilities * np.log2(probabilities + 1e-10))
        return entropy
    
    def multivariate_analysis(self, target_column, feature_columns=None):
        """Realiza análisis multivariado con una columna objetivo"""
        if feature_columns is None:
            feature_columns = [col for col in self.data.columns if col != target_column]
        
        target_type = self._get_column_type(target_column)
        analysis_results = {}
        
        for feature in feature_columns:
            feature_type = self._get_column_type(feature)
            
            if target_type == 'numeric' and feature_type == 'numeric':
                # Análisis numérico-numérico: correlación y regresión
                correlation = self.data[target_column].corr(self.data[feature])
                analysis_results[feature] = {
                    'analysis_type': 'numeric_correlation',
                    'correlation': correlation,
                    'p_value': stats.pearsonr(self.data[target_column].dropna(), 
                                            self.data[feature].dropna())[1]
                }
            
            elif target_type == 'numeric' and feature_type == 'categorical':
                # Análisis numérico-categórico: ANOVA
                groups = [group[target_column].dropna() for name, group in self.data.groupby(feature)]
                groups = [g for g in groups if len(g) > 0]
                
                if len(groups) > 1:
                    f_stat, p_value = stats.f_oneway(*groups)
                    analysis_results[feature] = {
                        'analysis_type': 'anova',
                        'f_statistic': f_stat,
                        'p_value': p_value,
                        'significant': p_value < 0.05
                    }
            
            elif target_type == 'categorical' and feature_type == 'categorical':
                # Análisis categórico-categórico: Chi-cuadrado
                contingency_table = pd.crosstab(self.data[target_column], self.data[feature])
                chi2, p_value, dof, expected = stats.chi2_contingency(contingency_table)
                
                analysis_results[feature] = {
                    'analysis_type': 'chi_square',
                    'chi_square': chi2,
                    'p_value': p_value,
                    'degrees_freedom': dof,
                    'significant': p_value < 0.05
                }
        
        return analysis_results
    
    def create_distribution_plot(self, columns, plot_type='histogram'):
        """Crea gráficos de distribución para múltiples columnas"""
        if not columns:
            raise ValueError("Se debe proporcionar al menos una columna")
        
        numeric_columns = [col for col in columns if col in self.column_types['numeric']]
        
        if not numeric_columns:
            raise ValueError("Se necesita al menos una columna numérica")
        
        if plot_type == 'histogram':
            fig = make_subplots(
                rows=len(numeric_columns), 
                cols=1,
                subplot_titles=numeric_columns,
                vertical_spacing=0.1
            )
            
            for i, column in enumerate(numeric_columns):
                fig.add_trace(
                    go.Histogram(x=self.data[column], name=column),
                    row=i+1, col=1
                )
            
            fig.update_layout(
                title="Distribución de Variables Numéricas",
                height=300 * len(numeric_columns),
                showlegend=False
            )
        
        elif plot_type == 'box':
            fig = make_subplots(
                rows=1, 
                cols=len(numeric_columns),
                subplot_titles=numeric_columns
            )
            
            for i, column in enumerate(numeric_columns):
                fig.add_trace(
                    go.Box(y=self.data[column], name=column),
                    row=1, col=i+1
                )
            
            fig.update_layout(
                title="Distribución de Variables Numéricas (Box Plot)",
                height=400,
                showlegend=False
            )
        
        return fig
    
    def create_correlation_heatmap(self, columns=None, method='pearson'):
        """Crea mapa de calor de correlaciones"""
        if columns is None:
            columns = self.column_types['numeric']
        
        if len(columns) < 2:
            raise ValueError("Se necesitan al menos 2 columnas para crear mapa de correlación")
        
        correlation_matrix = self.data[columns].corr(method=method)
        
        fig = go.Figure(data=go.Heatmap(
            z=correlation_matrix.values,
            x=correlation_matrix.columns,
            y=correlation_matrix.columns,
            colorscale='RdBu',
            zmid=0,
            text=correlation_matrix.values.round(3),
            texttemplate="%{text}",
            textfont={"size": 10},
            colorbar=dict(title="Correlación")
        ))
        
        fig.update_layout(
            title=f"Mapa de Correlación ({method.title()})",
            width=600,
            height=600
        )
        
        return fig
    
    def create_pairplot(self, columns=None, sample_size=1000):
        """Crea matriz de gráficos de dispersión"""
        if columns is None:
            columns = self.column_types['numeric'][:4]  # Limitar a 4 columnas para visualización
        
        if len(columns) < 2:
            raise ValueError("Se necesitan al menos 2 columnas numéricas")
        
        # Muestra aleatoria si el dataset es muy grande
        if len(self.data) > sample_size:
            data_sample = self.data[columns].sample(sample_size)
        else:
            data_sample = self.data[columns]
        
        fig = px.scatter_matrix(
            data_sample,
            dimensions=columns,
            title="Matriz de Gráficos de Dispersión"
        )
        
        fig.update_layout(
            width=800,
            height=800
        )
        
        return fig
    
    def create_feature_importance_plot(self, target_column, max_features=10):
        """Crea gráfico de importancia de características usando correlación"""
        if target_column not in self.column_types['numeric']:
            raise ValueError("La columna objetivo debe ser numérica")
        
        correlations = {}
        
        for column in self.column_types['numeric']:
            if column != target_column:
                corr = abs(self.data[target_column].corr(self.data[column]))
                if not np.isnan(corr):
                    correlations[column] = corr
        
        # Ordenar por importancia
        sorted_correlations = sorted(correlations.items(), key=lambda x: x[1], reverse=True)[:max_features]
        
        features = [item[0] for item in sorted_correlations]
        importances = [item[1] for item in sorted_correlations]
        
        fig = px.bar(
            x=importances,
            y=features,
            orientation='h',
            title=f"Importancia de Características (Correlación con {target_column})",
            labels={'x': 'Correlación Absoluta', 'y': 'Características'}
        )
        
        fig.update_layout(
            height=max(400, len(features) * 30),
            yaxis={'categoryorder': 'total ascending'}
        )
        
        return fig
    
    def time_series_analysis(self, date_column, value_columns):
        """Realiza análisis de series temporales"""
        if date_column not in self.column_types['datetime']:
            raise ValueError("La columna de fecha debe ser de tipo datetime")
        
        # Convertir a datetime si no lo está
        self.data[date_column] = pd.to_datetime(self.data[date_column])
        
        # Ordenar por fecha
        data_sorted = self.data.sort_values(date_column)
        
        analysis_results = {}
        
        for value_col in value_columns:
            if value_col in self.column_types['numeric']:
                # Análisis básico de tendencia
                time_series = data_sorted.set_index(date_column)[value_col].resample('M').mean()
                
                # Calcular tendencia
                x = np.arange(len(time_series))
                y = time_series.values
                slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
                
                analysis_results[value_col] = {
                    'trend_slope': slope,
                    'trend_r_squared': r_value**2,
                    'trend_p_value': p_value,
                    'seasonality_detected': self._detect_seasonality(time_series),
                    'data_points': len(time_series)
                }
        
        return analysis_results
    
    def _detect_seasonality(self, time_series, threshold=0.3):
        """Detecta estacionalidad básica en una serie temporal"""
        if len(time_series) < 24:  # Necesitamos al menos 2 años de datos mensuales
            return False
        
        # Fallback simple: comparar variabilidad estacional
        try:
            monthly_means = time_series.groupby(time_series.index.month).mean()
            cv = monthly_means.std() / monthly_means.mean()
            return cv > threshold
        except:
            return False