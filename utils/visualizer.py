import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np

class Visualizer:
    """Clase para generar visualizaciones interactivas con Plotly"""
    
    def __init__(self, data):
        self.data = data
        
        # Color palette for consistent styling
        self.color_palette = [
            '#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd',
            '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf'
        ]
    
    def create_chart(self, x_column, y_column, chart_type, group_column=None, title=None):
        """Crea un gráfico basado en los parámetros especificados"""
        
        # Prepare data
        plot_data = self.data.copy()
        
        # Handle missing values
        plot_data = plot_data.dropna(subset=[x_column, y_column])
        
        if len(plot_data) == 0:
            raise ValueError("No hay datos válidos para graficar después de eliminar valores faltantes")
        
        # Generate title if not provided
        if title is None:
            title = f"{chart_type.title()}: {y_column} vs {x_column}"
            if group_column:
                title += f" (agrupado por {group_column})"
        
        # Create chart based on type
        if chart_type == 'bar':
            return self._create_bar_chart(plot_data, x_column, y_column, group_column, title)
        elif chart_type == 'line':
            return self._create_line_chart(plot_data, x_column, y_column, group_column, title)
        elif chart_type == 'scatter':
            return self._create_scatter_chart(plot_data, x_column, y_column, group_column, title)
        elif chart_type == 'histogram':
            return self._create_histogram(plot_data, x_column, title)
        elif chart_type == 'box':
            return self._create_box_chart(plot_data, x_column, y_column, group_column, title)
        elif chart_type == 'area':
            return self._create_area_chart(plot_data, x_column, y_column, group_column, title)
        else:
            raise ValueError(f"Tipo de gráfico no soportado: {chart_type}")
    
    def _create_bar_chart(self, data, x_column, y_column, group_column, title):
        """Crea un gráfico de barras"""
        if group_column:
            # Aggregate data by group
            agg_data = data.groupby([x_column, group_column])[y_column].sum().reset_index()
            fig = px.bar(
                agg_data, 
                x=x_column, 
                y=y_column, 
                color=group_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        else:
            # Simple aggregation
            agg_data = data.groupby(x_column)[y_column].sum().reset_index()
            fig = px.bar(
                agg_data, 
                x=x_column, 
                y=y_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        
        self._apply_common_styling(fig)
        return fig
    
    def _create_line_chart(self, data, x_column, y_column, group_column, title):
        """Crea un gráfico de líneas"""
        if group_column:
            fig = px.line(
                data, 
                x=x_column, 
                y=y_column, 
                color=group_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        else:
            # Sort by x_column for better line visualization
            data_sorted = data.sort_values(x_column)
            fig = px.line(
                data_sorted, 
                x=x_column, 
                y=y_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        
        self._apply_common_styling(fig)
        return fig
    
    def _create_scatter_chart(self, data, x_column, y_column, group_column, title):
        """Crea un gráfico de dispersión"""
        if group_column:
            fig = px.scatter(
                data, 
                x=x_column, 
                y=y_column, 
                color=group_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        else:
            fig = px.scatter(
                data, 
                x=x_column, 
                y=y_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        
        # Add trend line for scatter plots
        if not group_column:
            # Calculate correlation
            correlation = data[x_column].corr(data[y_column])
            
            # Add trend line
            z = np.polyfit(data[x_column], data[y_column], 1)
            p = np.poly1d(z)
            
            fig.add_traces(
                go.Scatter(
                    x=data[x_column], 
                    y=p(data[x_column]),
                    mode='lines',
                    name=f'Tendencia (r={correlation:.3f})',
                    line=dict(dash='dash', color='red')
                )
            )
        
        self._apply_common_styling(fig)
        return fig
    
    def _create_histogram(self, data, column, title):
        """Crea un histograma"""
        fig = px.histogram(
            data, 
            x=column,
            title=title,
            nbins=30,
            color_discrete_sequence=self.color_palette
        )
        
        # Add statistics annotations
        mean_val = data[column].mean()
        median_val = data[column].median()
        
        fig.add_vline(
            x=mean_val, 
            line_dash="dash", 
            line_color="red",
            annotation_text=f"Media: {mean_val:.2f}"
        )
        
        fig.add_vline(
            x=median_val, 
            line_dash="dash", 
            line_color="green",
            annotation_text=f"Mediana: {median_val:.2f}"
        )
        
        self._apply_common_styling(fig)
        return fig
    
    def _create_box_chart(self, data, x_column, y_column, group_column, title):
        """Crea un gráfico de caja"""
        if group_column:
            fig = px.box(
                data, 
                x=x_column, 
                y=y_column, 
                color=group_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        else:
            fig = px.box(
                data, 
                x=x_column, 
                y=y_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        
        self._apply_common_styling(fig)
        return fig
    
    def _create_area_chart(self, data, x_column, y_column, group_column, title):
        """Crea un gráfico de área"""
        if group_column:
            fig = px.area(
                data, 
                x=x_column, 
                y=y_column, 
                color=group_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        else:
            # Sort by x_column for better area visualization
            data_sorted = data.sort_values(x_column)
            fig = px.area(
                data_sorted, 
                x=x_column, 
                y=y_column,
                title=title,
                color_discrete_sequence=self.color_palette
            )
        
        self._apply_common_styling(fig)
        return fig
    
    def _apply_common_styling(self, fig):
        """Aplica estilos comunes a todas las figuras"""
        fig.update_layout(
            font=dict(size=12),
            title_font=dict(size=16, color='#2c3e50'),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(
                gridcolor='lightgray',
                gridwidth=1,
                zeroline=True,
                zerolinecolor='lightgray'
            ),
            yaxis=dict(
                gridcolor='lightgray',
                gridwidth=1,
                zeroline=True,
                zerolinecolor='lightgray'
            ),
            hovermode='closest',
            margin=dict(l=60, r=60, t=80, b=60)
        )
        
        # Update traces for better interactivity
        fig.update_traces(
            hovertemplate='<b>%{fullData.name}</b><br>' +
                         'X: %{x}<br>' +
                         'Y: %{y}<br>' +
                         '<extra></extra>'
        )
    
    def create_correlation_heatmap(self, numeric_columns):
        """Crea un mapa de calor de correlaciones"""
        if len(numeric_columns) < 2:
            raise ValueError("Se necesitan al menos 2 columnas numéricas para crear un mapa de correlación")
        
        correlation_matrix = self.data[numeric_columns].corr()
        
        fig = px.imshow(
            correlation_matrix,
            text_auto=True,
            aspect="auto",
            title="Mapa de Correlación",
            color_continuous_scale='RdBu'
        )
        
        self._apply_common_styling(fig)
        return fig
    
    def create_distribution_comparison(self, columns):
        """Crea una comparación de distribuciones para múltiples columnas numéricas"""
        if not columns:
            raise ValueError("Se debe proporcionar al menos una columna")
        
        fig = go.Figure()
        
        for i, column in enumerate(columns):
            fig.add_trace(
                go.Histogram(
                    x=self.data[column],
                    name=column,
                    opacity=0.7,
                    marker_color=self.color_palette[i % len(self.color_palette)]
                )
            )
        
        fig.update_layout(
            title="Comparación de Distribuciones",
            xaxis_title="Valor",
            yaxis_title="Frecuencia",
            barmode='overlay'
        )
        
        self._apply_common_styling(fig)
        return fig
