import streamlit as st
import pandas as pd
import numpy as np
import io
import requests
import validators
from utils.data_analyzer import DataAnalyzer
from utils.visualizer import Visualizer
from utils.table_generator import TableGenerator
from utils.data_cleaner import DataCleaner
from utils.advanced_analyzer import AdvancedAnalyzer

def apply_custom_css(dark_mode=False):
    """Aplica estilos CSS personalizados para diseño empresarial"""
    if dark_mode:
        colors = {
            'primary': '#1a252f',
            'secondary': '#2d3748',
            'accent': '#4299e1',
            'success': '#38a169',
            'warning': '#ed8936',
            'danger': '#e53e3e',
            'light_gray': '#2d3748',
            'dark_gray': '#a0aec0',
            'info': '#3182ce',
            'bg_color': '#1a202c',
            'text_color': '#e2e8f0',
            'card_bg': '#2d3748',
            'border_color': '#4a5568'
        }
    else:
        colors = {
            'primary': '#2c3e50',
            'secondary': '#34495e',
            'accent': '#3498db',
            'success': '#27ae60',
            'warning': '#f39c12',
            'danger': '#e74c3c',
            'light_gray': '#ecf0f1',
            'dark_gray': '#7f8c8d',
            'info': '#17a2b8',
            'bg_color': '#ffffff',
            'text_color': '#2c3e50',
            'card_bg': '#ffffff',
            'border_color': '#e1e8ed'
        }
    
    st.markdown(f"""
    <style>
    /* Variables de color empresarial */
    :root {{
        --primary-color: {colors['primary']};
        --secondary-color: {colors['secondary']};
        --accent-color: {colors['accent']};
        --success-color: {colors['success']};
        --warning-color: {colors['warning']};
        --danger-color: {colors['danger']};
        --light-gray: {colors['light_gray']};
        --dark-gray: {colors['dark_gray']};
        --info-color: {colors['info']};
        --bg-color: {colors['bg_color']};
        --text-color: {colors['text_color']};
        --card-bg: {colors['card_bg']};
        --border-color: {colors['border_color']};
    }}
    
    /* Dark mode styles */
    .stApp {{
        background-color: var(--bg-color);
        color: var(--text-color);
    }}
    
    /* Dark mode toggle button */
    .dark-mode-toggle {{
        position: fixed;
        top: 10px;
        right: 10px;
        z-index: 1000;
        background: var(--accent-color);
        color: white;
        border: none;
        padding: 8px 12px;
        border-radius: 20px;
        cursor: pointer;
        font-size: 12px;
    }}
    
    .dark-mode-toggle:hover {{
        background: var(--secondary-color);
    }}
    
    /* Encabezado principal */
    .main-title {{
        text-align: center;
        color: var(--text-color);
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        background: linear-gradient(90deg, var(--primary-color) 0%, var(--secondary-color) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }}
    
    .main-subtitle {{
        text-align: center;
        color: var(--dark-gray);
        font-size: 1.1rem;
        opacity: 0.9;
    }}
    
    /* Header personalizado */
    .main-header {{
        background: linear-gradient(90deg, var(--primary-color) 0%, var(--secondary-color) 100%);
        padding: 2rem 1.5rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
    }}
    
    .main-header h1 {{
        margin: 0;
        font-size: 2.5rem;
        font-weight: 600;
    }}
    
    .main-header p {{
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
        opacity: 0.9;
    }}
    
    /* Tarjetas de sección */
    .section-card {{
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        color: var(--text-color);
    }}
    
    .section-header {{
        color: var(--text-color);
        font-size: 1.4rem;
        font-weight: 600;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid var(--accent-color);
        scroll-margin-top: 80px;
    }}
    
    /* Explanations and recommendations */
    .explanation-box {{
        background: var(--light-gray);
        border-left: 4px solid var(--info-color);
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
        color: var(--text-color);
    }}
    
    .recommendation-box {{
        background: #e8f5e8;
        border: 1px solid var(--success-color);
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }}
    
    .warning-box {{
        background: #fff3cd;
        border: 1px solid var(--warning-color);
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }}
    
    /* Button styling */
    .recommendation-button {{
        background: var(--success-color);
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 4px;
        margin: 0.25rem;
        cursor: pointer;
    }}
    
    /* Métricas personalizadas */
    .metric-container {{
        background: var(--light-gray);
        border-radius: 8px;
        padding: 1rem;
        text-align: center;
        margin: 0.5rem 0;
    }}
    
    .metric-value {{
        font-size: 2rem;
        font-weight: bold;
        color: var(--primary-color);
    }}
    
    .metric-label {{
        font-size: 0.9rem;
        color: var(--dark-gray);
        margin-top: 0.25rem;
    }}
    
    /* Mensajes de estado */
    .custom-success {{
        background: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        padding: 0.75rem 1rem;
        border-radius: 0.375rem;
        margin: 1rem 0;
    }}
    
    .custom-warning {{
        background: #fff3cd;
        border: 1px solid #ffeaa7;
        color: #856404;
        padding: 0.75rem 1rem;
        border-radius: 0.375rem;
        margin: 1rem 0;
    }}
    
    .custom-info {{
        background: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        padding: 0.75rem 1rem;
        border-radius: 0.375rem;
        margin: 1rem 0;
    }}
    
    .custom-danger {{
        background: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        padding: 0.75rem 1rem;
        border-radius: 0.375rem;
        margin: 1rem 0;
    }}
    </style>
    """, unsafe_allow_html=True)

def explain_concept(title, explanation, icon="ℹ️"):
    """Muestra una explicación de un concepto en una caja destacada"""
    st.markdown(f"""
    <div class="explanation-box">
        <h4>{icon} {title}</h4>
        <p>{explanation}</p>
    </div>
    """, unsafe_allow_html=True)

def show_recommendation(title, description, button_text="Aplicar Recomendación"):
    """Muestra una recomendación con botón para aplicarla"""
    st.markdown(f"""
    <div class="recommendation-box">
        <h4>💡 {title}</h4>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)

def load_from_file(uploaded_file):
    """Carga datos desde un archivo subido"""
    try:
        with st.spinner("🔄 Cargando y validando tu archivo..."):
            data = pd.read_csv(uploaded_file)
            
            if data.empty:
                st.markdown('<div class="custom-danger">❌ El archivo está vacío. Por favor, sube un archivo que contenga datos.</div>', unsafe_allow_html=True)
                return
            
            if len(data.columns) == 0:
                st.markdown('<div class="custom-danger">❌ El archivo no tiene columnas válidas.</div>', unsafe_allow_html=True)
                return
            
            # Guardar datos en session state
            st.session_state.data = data
            st.session_state.data_analyzer = DataAnalyzer(data)
            st.session_state.data_cleaner = DataCleaner(data, st.session_state.data_analyzer)
            st.session_state.advanced_analyzer = AdvancedAnalyzer(data, st.session_state.data_analyzer)
            st.session_state.data_source = f"Archivo: {uploaded_file.name}"
            
            show_data_summary(data, "archivo local")
            
    except Exception as e:
        st.markdown(f'<div class="custom-danger">❌ Error al cargar el archivo: {str(e)}</div>', unsafe_allow_html=True)
        explain_concept(
            "Error de carga",
            "No pudimos leer tu archivo. Asegúrate de que sea un archivo CSV válido y que esté bien formateado."
        )

def load_from_url(url):
    """Carga datos desde una URL externa"""
    # Validar URL
    if not validators.url(url):
        st.markdown('<div class="custom-danger">❌ La URL no es válida. Por favor verifica que esté escrita correctamente.</div>', unsafe_allow_html=True)
        return
    
    try:
        with st.spinner("🌐 Descargando archivo desde la URL..."):
            # Configurar headers para evitar bloqueos
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            # Descargar el archivo
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()  # Lanza excepción si hay error HTTP
            
            # Verificar que el contenido sea texto
            content_type = response.headers.get('content-type', '')
            if 'text' not in content_type and 'csv' not in content_type and 'application/octet-stream' not in content_type:
                st.markdown('<div class="custom-warning">⚠️ Advertencia: El archivo puede no ser un CSV válido según su tipo de contenido.</div>', unsafe_allow_html=True)
            
            # Intentar decodificar como CSV
            try:
                # Primero intentar con UTF-8
                csv_content = response.content.decode('utf-8')
            except UnicodeDecodeError:
                try:
                    # Si falla, intentar con latin-1
                    csv_content = response.content.decode('latin-1')
                except UnicodeDecodeError:
                    # Como último recurso, ignorar errores
                    csv_content = response.content.decode('utf-8', errors='ignore')
            
            # Crear DataFrame
            data = pd.read_csv(io.StringIO(csv_content))
            
            if data.empty:
                st.markdown('<div class="custom-danger">❌ El archivo descargado está vacío.</div>', unsafe_allow_html=True)
                return
            
            if len(data.columns) == 0:
                st.markdown('<div class="custom-danger">❌ El archivo descargado no tiene columnas válidas.</div>', unsafe_allow_html=True)
                return
            
            # Guardar datos en session state
            st.session_state.data = data
            st.session_state.data_analyzer = DataAnalyzer(data)
            st.session_state.data_cleaner = DataCleaner(data, st.session_state.data_analyzer)
            st.session_state.advanced_analyzer = AdvancedAnalyzer(data, st.session_state.data_analyzer)
            st.session_state.data_source = f"URL: {url}"
            
            st.markdown('<div class="custom-success">✅ ¡Archivo descargado y cargado exitosamente desde la URL!</div>', unsafe_allow_html=True)
            show_data_summary(data, "URL externa")
            
    except requests.exceptions.Timeout:
        st.markdown('<div class="custom-danger">❌ Tiempo de espera agotado. La URL tardó demasiado en responder.</div>', unsafe_allow_html=True)
    except requests.exceptions.ConnectionError:
        st.markdown('<div class="custom-danger">❌ Error de conexión. Verifica tu conexión a internet y que la URL sea accesible.</div>', unsafe_allow_html=True)
    except requests.exceptions.HTTPError as e:
        st.markdown(f'<div class="custom-danger">❌ Error HTTP {e.response.status_code}: No se pudo acceder al archivo en la URL.</div>', unsafe_allow_html=True)
    except pd.errors.EmptyDataError:
        st.markdown('<div class="custom-danger">❌ El archivo en la URL está vacío o no es un CSV válido.</div>', unsafe_allow_html=True)
    except pd.errors.ParserError as e:
        st.markdown('<div class="custom-danger">❌ Error al procesar el CSV: El formato del archivo no es válido.</div>', unsafe_allow_html=True)
        with st.expander("🔍 Detalles técnicos del error"):
            st.code(str(e))
    except Exception as e:
        st.markdown(f'<div class="custom-danger">❌ Error inesperado: {str(e)}</div>', unsafe_allow_html=True)

def show_data_summary(data, source_type):
    """Muestra un resumen de los datos cargados"""
    # Mostrar información básica del archivo
    st.subheader("📋 Información de tu archivo")
    
    # Mostrar fuente de datos
    st.markdown(f'<div class="custom-info">📍 Datos cargados desde: {source_type}</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f'<div class="metric-container"><div class="metric-value">{data.shape[0]:,}</div><div class="metric-label">Filas de datos</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-container"><div class="metric-value">{data.shape[1]}</div><div class="metric-label">Columnas</div></div>', unsafe_allow_html=True)
    with col3:
        missing_cells = data.isnull().sum().sum()
        st.markdown(f'<div class="metric-container"><div class="metric-value">{missing_cells:,}</div><div class="metric-label">Datos faltantes</div></div>', unsafe_allow_html=True)
    with col4:
        completeness = ((data.shape[0] * data.shape[1] - missing_cells) / (data.shape[0] * data.shape[1]) * 100)
        st.markdown(f'<div class="metric-container"><div class="metric-value">{completeness:.1f}%</div><div class="metric-label">Datos completos</div></div>', unsafe_allow_html=True)
    
    # Vista previa de los datos
    st.subheader("👀 Vista previa de tus datos")
    
    explain_concept(
        "Vista previa de datos",
        "Esta tabla te muestra cómo se ven tus datos. Cada fila representa un registro y cada columna una característica o variable."
    )
    
    # Opciones de vista separadas (no dropdown)
    st.write("**Elige qué parte de tus datos quieres ver:**")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        if st.button("📄 Ver primeras filas", use_container_width=True):
            st.session_state.preview_type = "head"
    with col2:
        if st.button("📄 Ver últimas filas", use_container_width=True):
            st.session_state.preview_type = "tail"
    with col3:
        if st.button("🎲 Ver muestra aleatoria", use_container_width=True):
            st.session_state.preview_type = "sample"
    with col4:
        if st.button("📊 Ver información de columnas", use_container_width=True):
            st.session_state.preview_type = "info"
    
    # Número de filas a mostrar
    preview_rows = st.slider("🔢 ¿Cuántas filas quieres ver?", 5, 50, 10)
    
    # Mostrar vista previa según selección
    preview_type = st.session_state.get('preview_type', 'head')
    
    if preview_type == "head":
        st.write("**📄 Primeras filas de tus datos:**")
        st.dataframe(data.head(preview_rows), use_container_width=True)
        explain_concept("Primeras filas", "Estas son las primeras filas de tu archivo. Te ayuda a ver cómo están organizados tus datos desde el inicio.")
    elif preview_type == "tail":
        st.write("**📄 Últimas filas de tus datos:**")
        st.dataframe(data.tail(preview_rows), use_container_width=True)
        explain_concept("Últimas filas", "Estas son las últimas filas de tu archivo. Útil para ver si hay cambios en el formato hacia el final.")
    elif preview_type == "sample":
        st.write("**🎲 Muestra aleatoria de tus datos:**")
        st.dataframe(data.sample(min(preview_rows, len(data))), use_container_width=True)
        explain_concept("Muestra aleatoria", "Esta es una selección aleatoria de filas. Te da una idea general de la variedad en tus datos.")
    elif preview_type == "info":
        st.write("**📊 Información detallada de cada columna:**")
        col_info = []
        for col in data.columns:
            col_info.append({
                'Columna': col,
                'Tipo de dato': str(data[col].dtype),
                'Datos válidos': data[col].count(),
                'Datos faltantes': data[col].isnull().sum(),
                'Valores únicos': data[col].nunique()
            })
        st.dataframe(pd.DataFrame(col_info), use_container_width=True)
        explain_concept("Información de columnas", "Esta tabla te muestra el tipo de datos en cada columna y si hay información faltante.")
    
    # Siguiente paso
    show_recommendation(
        "¿Qué sigue?",
        "Tu archivo se cargó correctamente. El siguiente paso es revisar si hay datos faltantes o errores que necesiten limpieza. Ve a la sección '🧹 Limpiar Datos' en el menú lateral."
    )

def main():
    st.set_page_config(
        page_title="Plataforma de Análisis de Datos CSV",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize dark mode state
    if 'dark_mode' not in st.session_state:
        st.session_state.dark_mode = False
    
    # Dark mode toggle in header
    col1, col2 = st.columns([6, 1])
    with col2:
        if st.button("🌙 Modo Oscuro" if not st.session_state.dark_mode else "☀️ Modo Claro", key="dark_mode_toggle"):
            st.session_state.dark_mode = not st.session_state.dark_mode
            st.rerun()
    
    apply_custom_css(st.session_state.dark_mode)
    
    # Header principal
    st.markdown("""
    <div class="main-header">
        <h1>📊 Plataforma de Análisis de Datos CSV</h1>
        <p>Herramienta profesional para análisis de datos - Diseñada para usuarios sin experiencia técnica</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    if 'data' not in st.session_state:
        st.session_state.data = None
    if 'data_analyzer' not in st.session_state:
        st.session_state.data_analyzer = None
    if 'data_cleaner' not in st.session_state:
        st.session_state.data_cleaner = None
    if 'advanced_analyzer' not in st.session_state:
        st.session_state.advanced_analyzer = None
    if 'processed_data' not in st.session_state:
        st.session_state.processed_data = None
    
    # Sidebar para navegación
    st.sidebar.markdown("### 🔧 Panel de Control")
    st.sidebar.markdown("Selecciona la sección donde quieres trabajar:")
    
    # Opciones de navegación separadas (sin dropdown)
    if st.sidebar.button("📁 1. Cargar Datos", use_container_width=True):
        st.session_state.current_section = "upload"
        st.session_state.scroll_to = "upload"
        st.rerun()
    if st.sidebar.button("🧹 2. Limpiar Datos", use_container_width=True):
        st.session_state.current_section = "clean"
        st.session_state.scroll_to = "clean"
        st.rerun()
    if st.sidebar.button("📊 3. Análisis Básico", use_container_width=True):
        st.session_state.current_section = "basic"
        st.session_state.scroll_to = "basic"
        st.rerun()
    if st.sidebar.button("🔬 4. Análisis Avanzado", use_container_width=True):
        st.session_state.current_section = "advanced"
        st.session_state.scroll_to = "advanced"
        st.rerun()
    if st.sidebar.button("📈 5. Crear Gráficos", use_container_width=True):
        st.session_state.current_section = "charts"
        st.session_state.scroll_to = "charts"
        st.rerun()
    if st.sidebar.button("📋 6. Tablas Dinámicas", use_container_width=True):
        st.session_state.current_section = "tables"
        st.session_state.scroll_to = "tables"
        st.rerun()
    if st.sidebar.button("❗ 7. Solución de Errores", use_container_width=True):
        st.session_state.current_section = "errors"
        st.session_state.scroll_to = "errors"
        st.rerun()
    
    # Obtener la sección actual
    if 'current_section' not in st.session_state:
        st.session_state.current_section = "upload"
    
    current_section = st.session_state.current_section
    
    # Add scroll functionality
    if 'scroll_to' in st.session_state:
        st.markdown(f'<script>document.getElementById("{st.session_state.scroll_to}").scrollIntoView();</script>', unsafe_allow_html=True)
        del st.session_state.scroll_to

    # SECCIÓN 1: CARGA DE DATOS
    if current_section == "upload":
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header" id="upload">📁 Paso 1: Carga y Validación de Datos</div>', unsafe_allow_html=True)
        
        explain_concept(
            "¿Qué es un archivo CSV?", 
            "Un archivo CSV (Valores Separados por Comas) es como una tabla de Excel pero en formato de texto simple. Contiene filas y columnas de datos que podemos analizar."
        )
        
        # Pestañas para diferentes métodos de carga
        tab1, tab2 = st.tabs(["💻 Desde tu computadora", "🌐 Desde una URL"])
        
        with tab1:
            st.write("**Opción 1: Sube un archivo desde tu computadora**")
            uploaded_file = st.file_uploader(
                "🔽 Selecciona tu archivo CSV", 
                type=['csv'],
                help="Haz clic aquí para buscar y subir tu archivo CSV desde tu computadora"
            )
            
            if uploaded_file is not None:
                load_from_file(uploaded_file)
        
        with tab2:
            st.write("**Opción 2: Carga desde una URL externa**")
            
            explain_concept(
                "¿Qué es una URL de archivo CSV?",
                "Una URL (dirección web) que apunta directamente a un archivo CSV en internet. Por ejemplo, datos públicos, reportes en línea, o archivos compartidos en la nube."
            )
            
            # Input para URL
            csv_url = st.text_input(
                "🔗 Pega aquí la URL de tu archivo CSV:",
                placeholder="https://ejemplo.com/datos.csv",
                help="Debe ser un enlace directo al archivo CSV"
            )
            
            # Ejemplos de URLs públicas
            with st.expander("📋 Ejemplos de URLs públicas para probar"):
                st.write("""
                **Puedes probar con estos datasets públicos:**
                - `https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv`
                - `https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv` 
                - `https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv`
                """)
                
                # Botones para cargar ejemplos rápidamente
                col1, col2, col3 = st.columns(3)
                with col1:
                    if st.button("🌺 Cargar Iris Dataset", use_container_width=True):
                        st.session_state.example_url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
                        st.rerun()
                with col2:
                    if st.button("🚢 Cargar Titanic Dataset", use_container_width=True):
                        st.session_state.example_url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
                        st.rerun()
                with col3:
                    if st.button("💰 Cargar Tips Dataset", use_container_width=True):
                        st.session_state.example_url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
                        st.rerun()
            
            # Si hay una URL de ejemplo seleccionada, usarla
            if 'example_url' in st.session_state:
                csv_url = st.session_state.example_url
                st.write(f"**URL seleccionada:** {csv_url}")
                # Limpiar la URL de ejemplo después de mostrarla
                del st.session_state.example_url
            
            if csv_url:
                if st.button("🌐 Cargar desde URL", type="primary", use_container_width=True):
                    load_from_url(csv_url)

        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # SECCIÓN 2: LIMPIEZA DE DATOS
    elif current_section == "clean":
        if st.session_state.data is None:
            st.markdown('<div class="warning-box">⚠️ Primero debes cargar un archivo en la sección "📁 Cargar Datos"</div>', unsafe_allow_html=True)
            return
        
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header" id="clean">🧹 Paso 2: Limpieza y Preparación de Datos</div>', unsafe_allow_html=True)
        
        explain_concept(
            "¿Por qué limpiar datos?",
            "Los datos frecuentemente tienen información faltante o errores. Limpiar los datos significa corregir estos problemas para obtener resultados más precisos en nuestro análisis."
        )
        
        data = st.session_state.data
        data_cleaner = st.session_state.data_cleaner
        
        # Análisis de datos faltantes
        st.subheader("🔍 Análisis de Datos Faltantes")
        missing_info = data_cleaner.detect_missing_data()
        
        # Mostrar resumen de datos faltantes
        missing_df = []
        for col, info in missing_info.items():
            if info['missing_count'] > 0:
                missing_df.append({
                    'Columna': col,
                    'Tipo de dato': info['data_type'],
                    'Datos faltantes': info['missing_count'],
                    'Porcentaje faltante': f"{info['missing_percentage']:.1f}%"
                })
        
        if missing_df:
            st.write("**📋 Columnas con datos faltantes:**")
            st.dataframe(pd.DataFrame(missing_df), use_container_width=True)
            
            explain_concept(
                "Interpretando la tabla",
                "Esta tabla muestra qué columnas tienen información faltante. El 'Porcentaje faltante' te dice qué tan grave es el problema en cada columna."
            )
            
            # Recomendaciones automáticas
            st.subheader("💡 Recomendaciones de Limpieza")
            suggestions = data_cleaner.get_cleaning_suggestions()
            
            # Selección de columna para limpiar
            st.write("**Paso 1: Selecciona la columna que quieres limpiar**")
            
            columns_with_missing = list(suggestions.keys())
            selected_column = None
            
            # Mostrar botones para cada columna con datos faltantes
            cols = st.columns(min(len(columns_with_missing), 4))
            for i, col in enumerate(columns_with_missing):
                with cols[i % 4]:
                    if st.button(f"🔧 Limpiar: {col}", use_container_width=True):
                        selected_column = col
                        st.session_state.selected_cleaning_column = col
            
            # Usar la columna seleccionada desde session state
            if 'selected_cleaning_column' in st.session_state:
                selected_column = st.session_state.selected_cleaning_column
            
            if selected_column:
                st.write(f"**Columna seleccionada: {selected_column}**")
                
                # Mostrar información específica de la columna
                col_info = suggestions[selected_column]
                explain_concept(
                    f"Información de la columna '{selected_column}'",
                    f"Esta columna es de tipo {col_info['data_type']} y tiene {missing_info[selected_column]['missing_count']} valores faltantes ({missing_info[selected_column]['missing_percentage']:.1f}% del total)."
                )
                
                # Recomendación automática
                suggested_method = col_info['suggested_method']
                available_methods = col_info['available_methods']
                
                show_recommendation(
                    f"Recomendación para '{selected_column}'",
                    f"Te recomendamos usar el método '{suggested_method}' para esta columna basado en el tipo de datos."
                )
                
                st.write("**Paso 2: Elige el método de limpieza**")
                
                # Explicaciones de métodos detalladas
                method_explanations = {
                    'mean': "📊 **Media**: Reemplaza valores faltantes con el promedio de la columna. Ideal para datos numéricos sin muchos valores atípicos.",
                    'median': "📈 **Mediana**: Usa el valor central ordenado. Mejor que la media cuando hay valores extremos.",
                    'mode': "🔵 **Moda**: Usa el valor más frecuente. Perfecto para datos categóricos.",
                    'drop': "🗑️ **Eliminar**: Borra las filas con valores faltantes. Usar solo si son pocos casos.",
                    'interpolate': "📉 **Interpolar**: Calcula valores intermedios basados en tendencias. Ideal para series temporales.",
                    'forward_fill': "➡️ **Rellenar hacia adelante**: Usa el último valor válido. Útil para datos secuenciales.",
                    'backward_fill': "⬅️ **Rellenar hacia atrás**: Usa el siguiente valor válido.",
                    'custom': "✏️ **Valor personalizado**: Te permite especificar exactamente qué valor usar.",
                    'zero': "0️⃣ **Cero**: Reemplaza con cero. Útil para conteos o mediciones."
                }
                
                # Mostrar métodos disponibles con explicaciones
                st.write("**Métodos disponibles para esta columna:**")
                selected_method = None
                
                # Mostrar la recomendación primero
                col1, col2 = st.columns([3, 1])
                with col1:
                    st.markdown(f"**🌟 Recomendado:** {method_explanations.get(suggested_method, 'Método recomendado')}")
                with col2:
                    if st.button(f"✅ Usar {suggested_method.title()}", key=f"rec_{suggested_method}"):
                        selected_method = suggested_method
                        st.session_state.selected_method = suggested_method
                
                st.write("**O elige otro método:**")
                
                # Mostrar otros métodos disponibles
                other_methods = [m for m in available_methods if m != suggested_method]
                for method in other_methods:
                    if method in method_explanations:
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            st.markdown(method_explanations[method])
                        with col2:
                            if st.button(f"Usar {method.title()}", key=f"method_{method}"):
                                selected_method = method
                                st.session_state.selected_method = method
                
                # Usar método seleccionado desde session state
                if 'selected_method' in st.session_state:
                    selected_method = st.session_state.selected_method
                
                # Mostrar interfaz para aplicar el método
                if selected_method:
                    st.write(f"**Método seleccionado: {selected_method.title()}**")
                    
                    # Configuración adicional para método personalizado
                    custom_value = None
                    if selected_method == 'custom':
                        st.write("**Especifica el valor personalizado:**")
                        if col_info['data_type'] == 'numeric':
                            custom_value = st.number_input("Valor numérico:", value=0.0)
                        else:
                            custom_value = st.text_input("Valor de texto:", value="")
                    
                    # Vista previa del efecto
                    with st.expander("🔍 Vista previa del efecto"):
                        current_missing = missing_info[selected_column]['missing_count']
                        if selected_method == 'drop':
                            st.write(f"- Se eliminarán {current_missing} filas")
                            st.write(f"- El archivo quedará con {len(data) - current_missing:,} filas")
                        else:
                            st.write(f"- Se reemplazarán {current_missing} valores faltantes")
                            st.write(f"- La columna quedará completa (0% datos faltantes)")
                    
                    # Botón para aplicar
                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        if st.button("🔧 Aplicar Limpieza", type="primary", use_container_width=True):
                            try:
                                with st.spinner("🔄 Aplicando limpieza..."):
                                    remaining_missing = data_cleaner.clean_missing_values(
                                        selected_column, 
                                        method=selected_method,
                                        custom_value=custom_value
                                    )
                                    
                                    # Actualizar datos en session state
                                    st.session_state.data = data_cleaner.data
                                    st.session_state.processed_data = data_cleaner.data
                                    
                                    st.markdown('<div class="custom-success">✅ ¡Limpieza aplicada exitosamente!</div>', unsafe_allow_html=True)
                                    st.write(f"Valores faltantes restantes en '{selected_column}': {remaining_missing}")
                                    
                                    # Limpiar selecciones
                                    if 'selected_cleaning_column' in st.session_state:
                                        del st.session_state.selected_cleaning_column
                                    if 'selected_method' in st.session_state:
                                        del st.session_state.selected_method
                                    
                                    st.rerun()
                                    
                            except Exception as e:
                                st.markdown(f'<div class="custom-danger">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            
            # Mostrar historial de limpieza
            if data_cleaner.cleaning_log:
                st.subheader("📝 Historial de Operaciones de Limpieza")
                explain_concept(
                    "Historial de limpieza",
                    "Aquí puedes ver todas las operaciones de limpieza que has realizado en tus datos."
                )
                for operation in data_cleaner.cleaning_log:
                    st.write(f"• {operation}")
            
            # Opción para resetear
            if st.button("🔄 Volver a los Datos Originales"):
                data_cleaner.reset_data()
                st.session_state.data = data_cleaner.data
                st.rerun()
        
        else:
            st.markdown('<div class="custom-success">🎉 ¡Excelente! Tus datos no tienen información faltante.</div>', unsafe_allow_html=True)
            show_recommendation(
                "Datos perfectos",
                "Tus datos están completos y listos para análisis. Puedes continuar al siguiente paso: '📊 Análisis Básico'."
            )
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # SECCIÓN 3: ANÁLISIS BÁSICO
    elif current_section == "basic":
        if st.session_state.data is None:
            st.markdown('<div class="warning-box">⚠️ Primero debes cargar un archivo en la sección "📁 Cargar Datos"</div>', unsafe_allow_html=True)
            return
        
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header" id="basic">📊 Paso 3: Análisis Básico de Datos</div>', unsafe_allow_html=True)
        
        explain_concept(
            "¿Qué es el análisis básico?",
            "El análisis básico te ayuda a entender qué tipo de información tienes y obtener estadísticas fundamentales como promedios, valores máximos y mínimos."
        )
        
        data = st.session_state.data
        analyzer = st.session_state.data_analyzer
        
        if analyzer is not None:
            column_types = analyzer.get_column_types()
        else:
            column_types = {'numeric': [], 'categorical': [], 'datetime': []}
        
        # Mostrar tipos de datos detectados
        st.subheader("🔍 Tipos de Datos Detectados")
        
        explain_concept(
            "Tipos de datos",
            "Tu información se clasifica automáticamente en diferentes tipos: Números (para cálculos), Categorías (para agrupar), y Fechas (para análisis temporal)."
        )
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("**🔢 Columnas Numéricas:**")
            st.write("*Datos con números que permiten hacer cálculos*")
            if column_types['numeric']:
                for col in column_types['numeric']:
                    st.write(f"• {col}")
            else:
                st.write("❌ No hay columnas numéricas")
        
        with col2:
            st.markdown("**📝 Columnas Categóricas:**")
            st.write("*Datos con categorías o etiquetas*")
            if column_types['categorical']:
                for col in column_types['categorical']:
                    st.write(f"• {col}")
            else:
                st.write("❌ No hay columnas categóricas")
        
        with col3:
            st.markdown("**📅 Columnas de Fecha:**")
            st.write("*Datos con fechas y horas*")
            if column_types['datetime']:
                for col in column_types['datetime']:
                    st.write(f"• {col}")
            else:
                st.write("❌ No hay columnas de fecha")
        
        # Selección de columnas para análisis
        st.subheader("📋 Seleccionar Columnas para Análisis")
        
        explain_concept(
            "Selección de columnas",
            "Elige qué columnas quieres analizar. Te recomendamos empezar con las columnas numéricas para obtener estadísticas útiles."
        )
        
        # Mostrar recomendación automática
        recommended_columns = column_types['numeric'][:5] if column_types['numeric'] else []
        if recommended_columns:
            show_recommendation(
                "Columnas recomendadas",
                f"Te sugerimos analizar estas columnas numéricas: {', '.join(recommended_columns)}"
            )
        
        # Opciones para seleccionar columnas
        st.write("**Elige las columnas que quieres analizar:**")
        
        # Botones para tipos de columnas
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📊 Seleccionar todas las numéricas", use_container_width=True):
                st.session_state.analysis_columns = column_types['numeric']
        
        with col2:
            if st.button("📝 Seleccionar todas las categóricas", use_container_width=True):
                st.session_state.analysis_columns = column_types['categorical']
        
        with col3:
            if st.button("📋 Seleccionar todas", use_container_width=True):
                st.session_state.analysis_columns = data.columns.tolist()
        
        # Selección manual también disponible
        if 'analysis_columns' not in st.session_state:
            st.session_state.analysis_columns = recommended_columns
        
        analysis_columns = st.multiselect(
            "O selecciona manualmente:",
            options=data.columns.tolist(),
            default=st.session_state.analysis_columns,
            help="Puedes seleccionar varias columnas manteniendo presionado Ctrl (o Cmd en Mac) mientras haces clic"
        )
        
        if analysis_columns:
            st.session_state.analysis_columns = analysis_columns
            
            # Análisis de columnas numéricas
            numeric_cols = [col for col in analysis_columns if col in column_types['numeric']]
            if numeric_cols:
                st.subheader("📈 Estadísticas de Columnas Numéricas")
                
                explain_concept(
                    "Estadísticas descriptivas",
                    "Estas estadísticas te dan un resumen completo de tus datos numéricos: el promedio, los valores mínimos y máximos, y cómo se distribuyen los datos."
                )
                
                # Mostrar estadísticas
                stats_df = data[numeric_cols].describe()
                
                # Formatear las estadísticas para mejor comprensión
                formatted_stats = stats_df.copy()
                formatted_stats.index = [
                    'Cantidad de datos',
                    'Promedio', 
                    'Desviación estándar',
                    'Valor mínimo',
                    '25% de los datos',
                    '50% de los datos (mediana)',
                    '75% de los datos', 
                    'Valor máximo'
                ]
                
                st.dataframe(formatted_stats, use_container_width=True)
                
                # Explicar cada estadística
                with st.expander("🤔 ¿Qué significan estas estadísticas?"):
                    st.write("""
                    - **Cantidad de datos**: Cuántos valores válidos hay en cada columna
                    - **Promedio**: La suma de todos los valores dividida entre el número total
                    - **Desviación estándar**: Qué tan dispersos están los datos del promedio
                    - **Valor mínimo/máximo**: Los valores más pequeño y más grande
                    - **25%, 50%, 75%**: Percentiles que te muestran cómo se distribuyen los datos
                    """)
            
            # Análisis de columnas categóricas
            categorical_cols = [col for col in analysis_columns if col in column_types['categorical']]
            if categorical_cols:
                st.subheader("📊 Análisis de Columnas Categóricas")
                
                explain_concept(
                    "Análisis categórico",
                    "Para las columnas categóricas, analizamos qué valores aparecen más frecuentemente y cuántas categorías diferentes existen."
                )
                
                for col in categorical_cols[:3]:  # Limitar a 3 columnas para evitar saturación
                    st.write(f"**📝 Análisis de '{col}':**")
                    
                    value_counts = data[col].value_counts().head(10)
                    total_values = len(data[col])
                    unique_values = data[col].nunique()
                    
                    # Mostrar información básica
                    col_info1, col_info2, col_info3 = st.columns(3)
                    with col_info1:
                        st.metric("Categorías únicas", unique_values)
                    with col_info2:
                        st.metric("Categoría más común", value_counts.index[0] if len(value_counts) > 0 else "N/A")
                    with col_info3:
                        percentage = (value_counts.iloc[0] / total_values * 100) if len(value_counts) > 0 else 0
                        st.metric("Frecuencia (%)", f"{percentage:.1f}%")
                    
                    # Tabla de frecuencias
                    freq_df = value_counts.to_frame()
                    freq_df.columns = ['Frecuencia']
                    freq_df['Porcentaje'] = (freq_df['Frecuencia'] / total_values * 100).round(1)
                    freq_df['Porcentaje'] = freq_df['Porcentaje'].astype(str) + '%'
                    
                    st.dataframe(freq_df, use_container_width=True)
                    st.write("---")
        
        else:
            st.markdown('<div class="custom-info">👆 Selecciona al menos una columna para ver el análisis.</div>', unsafe_allow_html=True)
        
        # Siguiente paso
        show_recommendation(
            "¿Qué sigue?",
            "Ya conoces las características básicas de tus datos. El siguiente paso es hacer un análisis más profundo con correlaciones. Ve a '🔬 Análisis Avanzado'."
        )
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # SECCIÓN 4: ANÁLISIS AVANZADO
    elif current_section == "advanced":
        if st.session_state.data is None:
            st.markdown('<div class="warning-box">⚠️ Primero debes cargar un archivo en la sección "📁 Cargar Datos"</div>', unsafe_allow_html=True)
            return
        
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header" id="advanced">🔬 Paso 4: Análisis Avanzado y Correlaciones</div>', unsafe_allow_html=True)
        
        explain_concept(
            "¿Qué es el análisis de correlación?",
            "La correlación te ayuda a descubrir si hay relaciones entre diferentes variables. Por ejemplo, si al aumentar una variable, otra también aumenta (correlación positiva) o disminuye (correlación negativa)."
        )
        
        data = st.session_state.data
        analyzer = st.session_state.data_analyzer
        advanced_analyzer = st.session_state.advanced_analyzer
        
        # Verificar que hay columnas numéricas
        numeric_cols = analyzer.get_column_types()['numeric'] if analyzer else []
        
        if len(numeric_cols) >= 2:
            st.subheader("📊 Análisis de Correlación")
            
            # Recomendación automática de columnas
            recommended_corr_cols = numeric_cols[:5]
            show_recommendation(
                "Columnas recomendadas para correlación",
                f"Te sugerimos analizar las correlaciones entre: {', '.join(recommended_corr_cols)}"
            )
            
            # Selección de columnas para correlación
            st.write("**Selecciona las columnas numéricas para analizar correlaciones:**")
            
            # Botones de selección rápida
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🎯 Usar columnas recomendadas", use_container_width=True):
                    st.session_state.correlation_columns = recommended_corr_cols
            
            with col2:
                if st.button("📊 Usar todas las columnas numéricas", use_container_width=True):
                    st.session_state.correlation_columns = numeric_cols
            
            # Selección manual
            if 'correlation_columns' not in st.session_state:
                st.session_state.correlation_columns = recommended_corr_cols
            
            correlation_cols = st.multiselect(
                "O selecciona manualmente:",
                options=numeric_cols,
                default=st.session_state.correlation_columns,
                help="Necesitas al menos 2 columnas para calcular correlaciones"
            )
            
            if len(correlation_cols) >= 2:
                st.session_state.correlation_columns = correlation_cols
                
                # Calcular correlaciones
                with st.spinner("🔄 Calculando correlaciones..."):
                    correlation_result = advanced_analyzer.correlation_analysis(correlation_cols)
                
                # Mostrar matriz de correlación
                st.subheader("📋 Matriz de Correlación")
                
                explain_concept(
                    "Interpretando la matriz de correlación",
                    "Los valores van de -1 a 1. Cerca de 1 = fuerte relación positiva, cerca de -1 = fuerte relación negativa, cerca de 0 = sin relación."
                )
                
                # Formatear la matriz para mejor visualización
                corr_matrix = correlation_result['correlation_matrix']
                corr_matrix_styled = corr_matrix.round(3)
                
                st.dataframe(corr_matrix_styled, use_container_width=True)
                
                # Interpretación de correlaciones fuertes
                if correlation_result['strong_correlations']:
                    st.subheader("🎯 Correlaciones Importantes Detectadas")
                    
                    explain_concept(
                        "Correlaciones fuertes",
                        "Estas son las relaciones más importantes que encontramos en tus datos. Te ayudan a entender qué variables se influyen mutuamente."
                    )
                    
                    for i, corr in enumerate(correlation_result['strong_correlations']):
                        col1, col2 = st.columns([3, 1])
                        
                        with col1:
                            correlation_value = corr['correlation']
                            if correlation_value > 0:
                                relationship = "📈 Relación positiva"
                                explanation = "Cuando una aumenta, la otra también tiende a aumentar"
                            else:
                                relationship = "📉 Relación negativa"
                                explanation = "Cuando una aumenta, la otra tiende a disminuir"
                            
                            st.write(f"**{corr['column1']} ↔ {corr['column2']}**")
                            st.write(f"{relationship} - {explanation}")
                        
                        with col2:
                            st.metric("Fuerza", f"{abs(correlation_value):.3f}")
                            st.write(f"({corr['strength']})")
                        
                        st.write("---")
                
                else:
                    st.markdown('<div class="custom-info">ℹ️ No se encontraron correlaciones fuertes (mayor a 0.7) entre las columnas seleccionadas.</div>', unsafe_allow_html=True)
                
                # Mapa de calor
                st.subheader("🎨 Mapa de Calor Visual")
                
                explain_concept(
                    "Mapa de calor",
                    "Este gráfico colorea las correlaciones: colores cálidos (rojos) = correlación positiva fuerte, colores fríos (azules) = correlación negativa fuerte."
                )
                
                if st.button("🎨 Generar Mapa de Calor", type="primary", use_container_width=True):
                    with st.spinner("🎨 Creando mapa de calor..."):
                        fig = advanced_analyzer.create_correlation_heatmap(correlation_cols)
                        st.plotly_chart(fig, use_container_width=True)
                        
                        st.markdown('<div class="custom-success">✅ Mapa de calor generado exitosamente</div>', unsafe_allow_html=True)
            
            else:
                st.markdown('<div class="custom-warning">⚠️ Selecciona al menos 2 columnas numéricas para calcular correlaciones.</div>', unsafe_allow_html=True)
        
        else:
            st.markdown('<div class="custom-warning">⚠️ Se necesitan al menos 2 columnas numéricas para realizar análisis de correlación.</div>', unsafe_allow_html=True)
            st.write("**Columnas numéricas disponibles:**", len(numeric_cols))
        
        # Siguiente paso
        show_recommendation(
            "¿Qué sigue?",
            "Ya entiendes las relaciones en tus datos. Ahora puedes crear gráficos visuales para presentar tu información. Ve a '📈 Crear Gráficos'."
        )
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # SECCIÓN 5: VISUALIZACIONES
    elif current_section == "charts":
        if st.session_state.data is None:
            st.markdown('<div class="warning-box">⚠️ Primero debes cargar un archivo en la sección "📁 Cargar Datos"</div>', unsafe_allow_html=True)
            return
        
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header" id="charts">📈 Paso 5: Crear Gráficos y Visualizaciones</div>', unsafe_allow_html=True)
        
        explain_concept(
            "¿Por qué crear gráficos?",
            "Los gráficos te ayudan a visualizar patrones, tendencias y relaciones en tus datos de manera fácil de entender. Una imagen vale más que mil números."
        )
        
        data = st.session_state.data
        analyzer = st.session_state.data_analyzer
        
        if analyzer is not None:
            column_types = analyzer.get_column_types()
        else:
            column_types = {'numeric': [], 'categorical': [], 'datetime': []}
        
        # Configuración del gráfico
        st.subheader("🎨 Configuración del Gráfico")
        
        # Paso 1: Seleccionar columnas
        st.write("**Paso 1: Selecciona las columnas para tu gráfico**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**🔤 Columna X (eje horizontal):**")
            x_options = data.columns.tolist()
            
            # Botones para selección rápida de X
            if column_types['categorical']:
                if st.button(f"📝 Usar categórica: {column_types['categorical'][0]}", key="x_cat"):
                    st.session_state.x_column = column_types['categorical'][0]
            
            if column_types['numeric']:
                if st.button(f"🔢 Usar numérica: {column_types['numeric'][0]}", key="x_num"):
                    st.session_state.x_column = column_types['numeric'][0]
            
            x_column = st.selectbox(
                "O selecciona manualmente:",
                options=x_options,
                key="x_manual",
                index=x_options.index(st.session_state.get('x_column', x_options[0])) if 'x_column' in st.session_state else 0
            )
        
        with col2:
            st.write("**📊 Columna Y (eje vertical):**")
            y_options = data.columns.tolist()
            
            # Botones para selección rápida de Y
            if column_types['numeric'] and len(column_types['numeric']) > 1:
                recommended_y = column_types['numeric'][1] if column_types['numeric'][0] == x_column else column_types['numeric'][0]
                if st.button(f"🔢 Usar numérica: {recommended_y}", key="y_num"):
                    st.session_state.y_column = recommended_y
            
            y_column = st.selectbox(
                "O selecciona manualmente:",
                options=y_options,
                key="y_manual",
                index=min(1, len(y_options)-1) if 'y_column' not in st.session_state else y_options.index(st.session_state.get('y_column', y_options[min(1, len(y_options)-1)]))
            )
        
        # Agrupación opcional
        st.write("**🎯 Agrupación (opcional):**")
        explain_concept(
            "Agrupación de datos",
            "Puedes agrupar tus datos por una columna categórica para ver diferentes colores o patrones en tu gráfico."
        )
        
        group_options = ["Sin agrupación"] + column_types['categorical']
        group_column = None
        
        # Botones para agrupación
        col1, col2 = st.columns(2)
        with col1:
            if st.button("❌ Sin agrupación", key="no_group"):
                group_column = None
                st.session_state.group_column = None
        
        with col2:
            if column_types['categorical']:
                if st.button(f"📝 Agrupar por: {column_types['categorical'][0]}", key="group_cat"):
                    group_column = column_types['categorical'][0]
                    st.session_state.group_column = group_column
        
        # Selección manual de agrupación
        if 'group_column' in st.session_state:
            group_column = st.session_state.group_column
        
        group_manual = st.selectbox(
            "O selecciona agrupación manualmente:",
            options=group_options,
            index=0 if group_column is None else (group_options.index(group_column) if group_column in group_options else 0)
        )
        
        if group_manual != "Sin agrupación":
            group_column = group_manual
        
        # Paso 2: Seleccionar tipo de gráfico
        st.write("**Paso 2: Elige el tipo de gráfico**")
        
        # Explicaciones de tipos de gráfico
        chart_explanations = {
            "bar": "📊 Gráfico de Barras: Perfecto para comparar categorías o grupos. Muestra la información en barras verticales.",
            "line": "📈 Gráfico de Líneas: Ideal para mostrar tendencias a lo largo del tiempo o secuencias ordenadas.",
            "scatter": "🔹 Gráfico de Dispersión: Excelente para ver relaciones entre dos variables numéricas.",
            "histogram": "📋 Histograma: Muestra cómo se distribuyen los valores de una variable numérica.",
            "box": "📦 Gráfico de Caja: Perfecto para comparar distribuciones y detectar valores atípicos.",
            "area": "🏔️ Gráfico de Área: Similar al de líneas pero rellena el área bajo la curva."
        }
        
        chart_types = {
            "Gráfico de Barras": "bar",
            "Gráfico de Líneas": "line", 
            "Gráfico de Dispersión": "scatter",
            "Histograma": "histogram",
            "Gráfico de Caja": "box",
            "Gráfico de Área": "area"
        }
        
        # Mostrar opciones de gráfico como botones
        selected_chart_type = None
        cols = st.columns(2)
        
        for i, (chart_name, chart_code) in enumerate(chart_types.items()):
            with cols[i % 2]:
                if st.button(f"Crear {chart_name}", key=f"chart_{chart_code}", use_container_width=True):
                    selected_chart_type = chart_code
                    st.session_state.selected_chart = chart_name
                
                st.write(chart_explanations[chart_code])
                st.write("---")
        
        # Usar selección desde session state
        if 'selected_chart' in st.session_state:
            selected_chart_name = st.session_state.selected_chart
            selected_chart_type = chart_types[selected_chart_name]
        
        # Paso 3: Configurar cantidad de datos
        if selected_chart_type:
            st.write("**Paso 3: Configurar visualización**")
            
            total_rows = len(data)
            
            explain_concept(
                "Cantidad de datos a mostrar",
                f"Tu archivo tiene {total_rows:,} filas. Para gráficos más rápidos y claros, puedes mostrar una muestra de los datos."
            )
            
            # Opciones de cantidad de datos
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("📊 Todos los datos", key="all_data"):
                    st.session_state.max_rows = total_rows
            
            with col2:
                if st.button("🎯 Muestra (1000 filas)", key="sample_data"):
                    st.session_state.max_rows = min(1000, total_rows)
            
            with col3:
                if st.button("⚡ Rápido (500 filas)", key="fast_data"):
                    st.session_state.max_rows = min(500, total_rows)
            
            # Control manual
            max_rows = st.session_state.get('max_rows', min(1000, total_rows))
            max_rows = st.slider(
                "O selecciona manualmente cuántas filas mostrar:",
                min_value=100,
                max_value=total_rows,
                value=max_rows,
                step=100
            )
            
            # Paso 4: Generar gráfico
            st.write("**Paso 4: Crear tu gráfico**")
            
            if st.button("🎨 Generar Gráfico", type="primary", use_container_width=True):
                try:
                    with st.spinner("🎨 Creando tu gráfico..."):
                        # Preparar datos
                        if max_rows < total_rows:
                            plot_data = data.sample(max_rows)
                            st.markdown(f'<div class="custom-info">ℹ️ Mostrando muestra de {max_rows:,} filas de {total_rows:,} total</div>', unsafe_allow_html=True)
                        else:
                            plot_data = data
                        
                        # Crear visualización
                        visualizer = Visualizer(plot_data)
                        fig = visualizer.create_chart(
                            x_column=x_column,
                            y_column=y_column,
                            chart_type=selected_chart_type,
                            group_column=group_column
                        )
                        
                        # Mostrar gráfico
                        chart_names = {
                            "bar": "Gráfico de Barras",
                            "line": "Gráfico de Líneas", 
                            "scatter": "Gráfico de Dispersión",
                            "histogram": "Histograma",
                            "box": "Gráfico de Caja",
                            "area": "Gráfico de Área"
                        }
                        chart_display_name = chart_names.get(selected_chart_type, "Gráfico")
                        st.subheader(f"📈 Tu {chart_display_name}")
                        st.plotly_chart(fig, use_container_width=True)
                        
                        st.markdown('<div class="custom-success">✅ ¡Gráfico creado exitosamente!</div>', unsafe_allow_html=True)
                        
                        # Interpretación automática
                        with st.expander("🤔 ¿Cómo interpretar este gráfico?"):
                            if selected_chart_type == "bar":
                                st.write("Este gráfico de barras te muestra comparaciones entre categorías. Las barras más altas representan valores mayores.")
                            elif selected_chart_type == "line":
                                st.write("Este gráfico de líneas muestra la tendencia de los datos. Puedes ver si hay patrones de crecimiento o decrecimiento.")
                            elif selected_chart_type == "scatter":
                                st.write("Este gráfico de dispersión te ayuda a ver la relación entre dos variables. Los puntos agrupados indican correlación.")
                            elif selected_chart_type == "histogram":
                                st.write("Este histograma muestra cómo se distribuyen tus datos. Te dice si la mayoría de valores están en el centro o en los extremos.")
                            elif selected_chart_type == "box":
                                st.write("Este gráfico de caja muestra la distribución de tus datos y detecta valores atípicos (puntos fuera de la caja).")
                            elif selected_chart_type == "area":
                                st.write("Este gráfico de área es similar al de líneas pero enfatiza el volumen acumulado de los datos.")
                
                except Exception as e:
                    st.markdown(f'<div class="custom-danger">❌ Error al generar el gráfico: {str(e)}</div>', unsafe_allow_html=True)
                    st.write("**Consejos para solucionar el error:**")
                    st.write("- Verifica que las columnas seleccionadas sean compatibles con el tipo de gráfico")
                    st.write("- Para histogramas, la columna X debe ser numérica")
                    st.write("- Para gráficos de dispersión, ambas columnas deben ser numéricas")
        
        # Siguiente paso
        show_recommendation(
            "¿Qué sigue?",
            "Ya tienes gráficos que muestran tus datos visualmente. El último paso es crear tablas dinámicas para análisis detallado. Ve a '📋 Tablas Dinámicas'."
        )
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # SECCIÓN 6: TABLAS DINÁMICAS
    elif current_section == "tables":
        if st.session_state.data is None:
            st.markdown('<div class="warning-box">⚠️ Primero debes cargar un archivo en la sección "📁 Cargar Datos"</div>', unsafe_allow_html=True)
            return
        
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header" id="tables">📋 Paso 6: Crear Tablas Dinámicas</div>', unsafe_allow_html=True)
        
        explain_concept(
            "¿Qué es una tabla dinámica?",
            "Una tabla dinámica te permite resumir y agrupar grandes cantidades de datos de manera organizada. Es como crear un resumen personalizado de tu información."
        )
        
        data = st.session_state.data
        analyzer = st.session_state.data_analyzer
        
        if analyzer is not None:
            column_types = analyzer.get_column_types()
        else:
            column_types = {'numeric': [], 'categorical': [], 'datetime': []}
        
        # Configuración de tabla dinámica
        st.subheader("⚙️ Configuración de Tabla Dinámica")
        
        # Paso 1: Columnas de índice (filas)
        st.write("**Paso 1: Selecciona columnas para las filas**")
        explain_concept(
            "Columnas de filas",
            "Estas columnas formarán las filas de tu tabla. Generalmente usamos columnas categóricas para agrupar la información."
        )
        
        # Recomendaciones automáticas
        recommended_index = column_types['categorical'][:2] if column_types['categorical'] else []
        if recommended_index:
            show_recommendation(
                "Columnas recomendadas para filas",
                f"Te sugerimos usar: {', '.join(recommended_index)}"
            )
        
        # Botones de selección rápida para índices
        col1, col2 = st.columns(2)
        with col1:
            if recommended_index and st.button("🎯 Usar recomendadas", key="rec_index"):
                st.session_state.index_columns = recommended_index
        
        with col2:
            if column_types['categorical'] and st.button("📝 Usar todas categóricas", key="all_cat_index"):
                st.session_state.index_columns = column_types['categorical']
        
        # Selección manual
        index_cols = st.multiselect(
            "O selecciona manualmente:",
            options=data.columns.tolist(),
            default=st.session_state.get('index_columns', recommended_index),
            help="Puedes seleccionar múltiples columnas para crear grupos más detallados"
        )
        
        # Paso 2: Columnas de valores
        st.write("**Paso 2: Selecciona columnas para calcular**")
        explain_concept(
            "Columnas de valores",
            "Estas son las columnas numéricas que queremos resumir (sumar, promediar, contar, etc.). Solo funcionan con números."
        )
        
        # Recomendaciones para valores
        recommended_values = column_types['numeric'][:3] if column_types['numeric'] else []
        if recommended_values:
            show_recommendation(
                "Columnas recomendadas para valores",
                f"Te sugerimos calcular: {', '.join(recommended_values)}"
            )
        
        # Botones de selección rápida para valores
        col1, col2 = st.columns(2)
        with col1:
            if recommended_values and st.button("🎯 Usar recomendadas", key="rec_values"):
                st.session_state.value_columns = recommended_values
        
        with col2:
            if column_types['numeric'] and st.button("🔢 Usar todas numéricas", key="all_num_values"):
                st.session_state.value_columns = column_types['numeric']
        
        # Selección manual de valores
        value_cols = st.multiselect(
            "O selecciona manualmente:",
            options=column_types['numeric'],
            default=st.session_state.get('value_columns', recommended_values),
            help="Solo puedes seleccionar columnas numéricas para hacer cálculos"
        )
        
        # Paso 3: Función de agregación
        st.write("**Paso 3: Elige cómo calcular los valores**")
        
        aggregation_explanations = {
            "sum": "➕ Suma: Suma todos los valores de cada grupo",
            "mean": "📊 Promedio: Calcula el promedio de cada grupo", 
            "count": "🔢 Contar: Cuenta cuántos elementos hay en cada grupo",
            "min": "⬇️ Mínimo: Encuentra el valor más pequeño de cada grupo",
            "max": "⬆️ Máximo: Encuentra el valor más grande de cada grupo",
            "std": "📈 Desviación: Mide qué tan dispersos están los valores"
        }
        
        # Mostrar opciones de agregación como botones
        aggregation_functions = ["sum", "mean", "count", "min", "max", "std"]
        selected_aggregation = None
        
        cols = st.columns(2)
        for i, agg_func in enumerate(aggregation_functions):
            with cols[i % 2]:
                if st.button(f"Usar {agg_func}", key=f"agg_{agg_func}", use_container_width=True):
                    selected_aggregation = agg_func
                    st.session_state.aggregation = agg_func
                
                st.write(aggregation_explanations[agg_func])
        
        # Usar agregación desde session state
        aggregation = st.session_state.get('aggregation', 'mean')
        if selected_aggregation:
            aggregation = selected_aggregation
        
        # Selección manual también disponible
        aggregation = st.selectbox(
            "O selecciona manualmente:",
            options=aggregation_functions,
            index=aggregation_functions.index(aggregation),
            format_func=lambda x: f"{x} - {aggregation_explanations[x].split(': ')[1]}"
        )
        
        # Paso 4: Opciones de datos
        st.write("**Paso 4: Configurar cantidad de datos**")
        
        explain_concept(
            "Filtro de datos",
            "Puedes elegir qué parte de tus datos incluir en la tabla dinámica: todos, solo las primeras filas, o solo las últimas."
        )
        
        # Opciones de vista de datos
        data_view_options = {
            "Todos los datos": "all",
            "Primeras filas": "head", 
            "Últimas filas": "tail"
        }
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📊 Todos los datos", key="view_all"):
                st.session_state.data_view = "all"
        
        with col2:
            if st.button("📄 Primeras filas", key="view_head"):
                st.session_state.data_view = "head"
        
        with col3:
            if st.button("📄 Últimas filas", key="view_tail"):
                st.session_state.data_view = "tail"
        
        # Configuración de número de filas si no es "todos"
        data_view = st.session_state.get('data_view', 'all')
        n_rows = 1000
        
        if data_view in ['head', 'tail']:
            n_rows = st.slider(
                "¿Cuántas filas incluir?",
                min_value=100,
                max_value=min(5000, len(data)),
                value=1000,
                step=100
            )
        
        # Paso 5: Generar tabla dinámica
        st.write("**Paso 5: Crear tu tabla dinámica**")
        
        if index_cols and value_cols:
            if st.button("📋 Generar Tabla Dinámica", type="primary", use_container_width=True):
                try:
                    with st.spinner("📋 Creando tu tabla dinámica..."):
                        # Preparar datos según la vista seleccionada
                        if data_view == "head":
                            table_data = data.head(n_rows)
                            st.markdown(f'<div class="custom-info">ℹ️ Usando las primeras {n_rows:,} filas</div>', unsafe_allow_html=True)
                        elif data_view == "tail":
                            table_data = data.tail(n_rows)
                            st.markdown(f'<div class="custom-info">ℹ️ Usando las últimas {n_rows:,} filas</div>', unsafe_allow_html=True)
                        else:
                            table_data = data
                            st.markdown(f'<div class="custom-info">ℹ️ Usando todos los datos ({len(data):,} filas)</div>', unsafe_allow_html=True)
                        
                        # Crear tabla dinámica
                        table_generator = TableGenerator(table_data, analyzer)
                        pivot_table = table_generator.create_pivot_table(
                            index_cols=index_cols,
                            value_cols=value_cols,
                            aggfunc=aggregation
                        )
                        
                        # Mostrar tabla dinámica
                        st.subheader("📋 Tu Tabla Dinámica")
                        
                        # Aplicar formato con colores
                        styled_table = table_generator.apply_color_coding(pivot_table)
                        if styled_table is not None:
                            st.dataframe(styled_table, use_container_width=True)
                        else:
                            st.dataframe(pivot_table, use_container_width=True)
                        
                        st.markdown('<div class="custom-success">✅ ¡Tabla dinámica creada exitosamente!</div>', unsafe_allow_html=True)
                        
                        # Mostrar resumen
                        if pivot_table is not None:
                            st.subheader("📊 Resumen de la Tabla")
                            col1, col2, col3 = st.columns(3)
                            
                            with col1:
                                st.metric("Filas en tabla", len(pivot_table))
                            with col2:
                                st.metric("Columnas en tabla", len(pivot_table.columns))
                            with col3:
                                st.metric("Función aplicada", aggregation.capitalize())
                        
                        # Opciones de descarga
                        st.subheader("💾 Descargar Resultados")
                        
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            # Descargar como CSV
                            csv_data = table_generator.to_csv(pivot_table)
                            st.download_button(
                                label="📄 Descargar CSV",
                                data=csv_data,
                                file_name=f"tabla_dinamica_{pd.Timestamp.now().strftime('%Y%m%d_%H%M')}.csv",
                                mime="text/csv",
                                use_container_width=True
                            )
                        
                        with col2:
                            # Descargar como Excel
                            excel_data = table_generator.to_excel(pivot_table, include_summary=True)
                            st.download_button(
                                label="📊 Descargar Excel",
                                data=excel_data,
                                file_name=f"tabla_dinamica_{pd.Timestamp.now().strftime('%Y%m%d_%H%M')}.xlsx",
                                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                use_container_width=True
                            )
                        
                        # Interpretación de resultados
                        with st.expander("🤔 ¿Cómo interpretar esta tabla?"):
                            st.write(f"""
                            **Tu tabla dinámica muestra:**
                            - **Filas**: Agrupadas por {', '.join(index_cols)}
                            - **Valores**: {aggregation.capitalize()} de {', '.join(value_cols)}
                            - **Interpretación**: Cada celda muestra el {aggregation} de los valores para cada combinación de grupos
                            
                            **Los colores te ayudan a identificar:**
                            - Valores más altos = colores más intensos
                            - Patrones y tendencias = distribución de colores
                            """)
                
                except Exception as e:
                    st.markdown(f'<div class="custom-danger">❌ Error al crear la tabla dinámica: {str(e)}</div>', unsafe_allow_html=True)
                    st.write("**Consejos para solucionar el error:**")
                    st.write("- Verifica que las columnas de valores sean numéricas")
                    st.write("- Asegúrate de seleccionar al menos una columna de cada tipo")
                    st.write("- Prueba con menos columnas si el error persiste")
        
        else:
            if not index_cols:
                st.markdown('<div class="custom-warning">⚠️ Selecciona al menos una columna para las filas</div>', unsafe_allow_html=True)
            if not value_cols:
                st.markdown('<div class="custom-warning">⚠️ Selecciona al menos una columna numérica para los valores</div>', unsafe_allow_html=True)
        
        # Mensaje de finalización
        show_recommendation(
            "¡Felicitaciones!",
            "Has completado todos los pasos del análisis de datos. Tu tabla dinámica te da un resumen profesional de tu información. Puedes descargar los resultados y usarlos en presentaciones o reportes."
        )
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Información del archivo cargado en sidebar
    if st.session_state.data is not None:
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 📄 Archivo Actual")
        
        # Mostrar fuente de datos
        data_source = st.session_state.get('data_source', 'Archivo cargado')
        st.sidebar.markdown(f"**Fuente:** {data_source}")
        
        # Métricas básicas
        data = st.session_state.data
        st.sidebar.markdown(f"**Filas:** {data.shape[0]:,}")
        st.sidebar.markdown(f"**Columnas:** {data.shape[1]}")
        
        missing_cells = data.isnull().sum().sum()
        completeness = ((data.shape[0] * data.shape[1] - missing_cells) / (data.shape[0] * data.shape[1]) * 100)
        st.sidebar.markdown(f"**Completitud:** {completeness:.1f}%")
        
        # Botón para cargar nuevo archivo
        if st.sidebar.button("🔄 Cargar Nuevo Archivo"):
            # Limpiar datos del session state
            for key in ['data', 'data_analyzer', 'data_cleaner', 'advanced_analyzer', 'data_source']:
                if key in st.session_state:
                    del st.session_state[key]
            st.session_state.current_section = "upload"
            st.rerun()
    
    # Sección de ayuda en sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 💡 Ayuda Rápida")
    
    with st.sidebar.expander("🤔 ¿Necesitas ayuda?"):
        st.write("""
        **Pasos básicos:**
        1. 📁 Carga tu archivo CSV (desde computadora o URL)
        2. 🧹 Limpia datos faltantes
        3. 📊 Revisa estadísticas básicas
        4. 🔬 Analiza correlaciones
        5. 📈 Crea gráficos
        6. 📋 Genera tablas dinámicas
        
        **Consejos:**
        - Sigue el orden de los pasos
        - Lee las explicaciones en cada sección
        - Usa las recomendaciones automáticas
        - Puedes cargar datos desde URLs públicas
        """)
    
    # SECCIÓN 7: ERRORES Y SOLUCIONES
    if current_section == "errors":
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header" id="errors">❗ Solución de Errores Comunes</div>', unsafe_allow_html=True)
        
        explain_concept(
            "¿Por qué aparecen errores?",
            "Los errores son normales cuando trabajas con datos. Esta sección te ayuda a identificar y resolver los problemas más comunes que pueden aparecer."
        )
        
        # Error 1: Archivos CSV mal formateados
        st.subheader("📄 Problemas con Archivos CSV")
        with st.expander("❌ Error: 'No se puede leer el archivo CSV'"):
            st.write("""
            **Causas posibles:**
            - El archivo no es realmente un CSV
            - Tiene caracteres especiales o codificación incorrecta
            - Está corrupto o incompleto
            
            **Soluciones:**
            1. **Verifica el formato:** Abre el archivo en Excel o un editor de texto para confirmar que es CSV
            2. **Guarda como CSV:** Si está en Excel, usa "Guardar como" → "CSV (separado por comas)"
            3. **Revisa la codificación:** Asegúrate de que use UTF-8
            4. **Prueba con otro archivo:** Usa uno de nuestros datasets de ejemplo para probar
            """)
        
        with st.expander("⚠️ Error: 'La aplicación está lenta'"):
            st.write("""
            **Causas:** Archivo muy grande o muchos datos
            
            **Soluciones rápidas:**
            1. **Usa muestras:** En gráficos, selecciona "⚡ Rápido (500 filas)"
            2. **Reduce columnas:** Elimina columnas innecesarias antes de cargar
            3. **Filtra datos:** Usa menos filas en las visualizaciones
            4. **Reinicia:** Si se pone muy lento, refresca la página
            """)
        
        # Error 2: Problemas de datos
        st.subheader("🔢 Problemas con los Datos")
        with st.expander("❌ Error: 'No hay columnas numéricas'"):
            st.write("""
            **Causa:** Tus datos no tienen números para hacer cálculos
            
            **Soluciones:**
            1. **Revisa tus datos:** Confirma que tienes columnas con números
            2. **Convierte texto a números:** Si tienes números como texto ("123"), limpia los datos
            3. **Usa análisis categórico:** Puedes analizar categorías aunque no tengas números
            """)
        
        with st.expander("⚠️ Error: 'Demasiados datos faltantes'"):
            st.write("""
            **Causa:** Muchas celdas vacías en tus datos
            
            **Soluciones:**
            1. **Ve a Limpiar Datos:** Usa la sección de limpieza para arreglar esto
            2. **Elimina filas vacías:** Usa el método "Eliminar" si hay pocas filas
            3. **Rellena con valores:** Usa promedio, mediana o valores personalizados
            """)
        
        # Error 3: Problemas de gráficos
        st.subheader("📊 Problemas con Gráficos")
        with st.expander("❌ Error: 'No se puede crear el gráfico'"):
            st.write("""
            **Soluciones:**
            1. **Revisa las columnas:** Usa numéricas para ejes Y, categóricas para X
            2. **Cambia el tipo:** Prueba otro tipo de gráfico
            3. **Limpia los datos:** Asegúrate de no tener valores faltantes
            """)
        
        # Consejos generales
        st.subheader("💡 Consejos Generales")
        
        st.markdown("""
        **🔄 Solución universal: Refresca la página**
        - Si algo no funciona, presiona F5 o refresca la página
        - Esto limpia la memoria y reinicia la aplicación
        
        **🚀 Optimización de rendimiento**
        - Trabaja con archivos de menos de 50MB
        - Usa muestras de datos para gráficos
        - Limpia datos innecesarios antes de cargar
        
        **📞 ¿Aún tienes problemas?**
        - Verifica que tu archivo sea realmente CSV
        - Prueba con datos más simples primero
        - Sigue el orden: Cargar → Limpiar → Analizar → Visualizar
        """)
        
        st.markdown('</div>', unsafe_allow_html=True)

    # Si no hay datos cargados, mostrar mensaje de inicio
    if st.session_state.data is None and current_section != "upload" and current_section != "errors":
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header">🚀 Bienvenido a la Plataforma de Análisis</div>', unsafe_allow_html=True)
        
        st.markdown("""
        ### 👋 ¡Hola! Te damos la bienvenida
        
        Esta plataforma está diseñada especialmente para personas sin experiencia en análisis de datos. 
        Te guiaremos paso a paso para convertir tus datos en información valiosa.
        
        **🎯 ¿Qué puedes hacer aquí?**
        
        **📁 Análisis de Archivos CSV:**
        - Carga archivos de datos desde tu computadora
        - Validación automática de la información
        - Vista previa inteligente de tus datos
        
        **🧹 Limpieza Automática:**
        - Detección de datos faltantes
        - Recomendaciones personalizadas de limpieza
        - Explicaciones claras de cada acción
        
        **📊 Análisis Profesional:**
        - Estadísticas descriptivas automáticas
        - Análisis de correlaciones avanzado
        - Interpretación fácil de entender
        
        **📈 Visualizaciones:**
        - 6 tipos de gráficos interactivos
        - Configuración guiada paso a paso
        - Interpretación automática de resultados
        
        **📋 Tablas Dinámicas:**
        - Resúmenes profesionales de datos
        - Exportación a Excel y CSV
        - Formato con colores inteligentes
        """)
        
        st.markdown('<div class="custom-info">💡 Comienza subiendo un archivo CSV usando el botón "📁 1. Cargar Datos" en el menú lateral</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()