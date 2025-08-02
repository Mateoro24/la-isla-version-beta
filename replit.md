# Overview

This is a comprehensive enterprise-grade CSV data analysis platform built with Streamlit. The application features advanced data cleaning capabilities, multiple analysis modules, interactive visualizations, and downloadable pivot tables. The system includes automated data preprocessing, intelligent missing value handling, correlation analysis, and professional styling. It's designed as a complete business intelligence tool for non-technical users to perform sophisticated data analysis.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Streamlit for web interface with enterprise-grade styling
- **Layout**: Wide layout with modular section-based navigation via sidebar
- **State Management**: Comprehensive session state for data, analyzers, and cleaning operations
- **User Interface**: Professional Spanish language interface with custom CSS styling, neutral color scheme
- **Design System**: Enterprise-focused design with custom CSS variables, gradient headers, and card-based sections

## Backend Architecture
- **Modular Design**: Separated into specialized utility classes:
  - `DataAnalyzer`: Handles data type detection and validation
  - `DataCleaner`: Advanced data cleaning and preprocessing with automated suggestions
  - `AdvancedAnalyzer`: Statistical analysis, correlations, and multivariate analysis
  - `Visualizer`: Creates interactive charts using Plotly with enhanced options
  - `TableGenerator`: Generates formatted pivot tables with color coding and export options
- **Data Processing**: Enhanced Pandas and NumPy integration with SciPy for advanced statistics
- **File Handling**: Robust CSV processing with multiple preview options (head, tail, sample, info)

## Data Analysis Components
- **Automatic Type Detection**: Advanced detection of numeric, categorical, and datetime columns
- **Data Cleaning**: Intelligent missing value detection with automated cleaning suggestions
- **Statistical Analysis**: Comprehensive descriptive statistics, correlation matrices, and multivariate analysis
- **Pivot Table Generation**: Enhanced table creation with data filtering options (head, tail, all data)
- **Chart Types**: Six interactive chart types with data sampling and grouping options
- **Export Capabilities**: Multi-format export (CSV, Excel) with metadata and summaries

## Visualization System
- **Interactive Charts**: Plotly-based visualizations with consistent color schemes
- **Chart Customization**: Support for grouping, custom titles, and multiple chart types
- **Data Preprocessing**: Automatic handling of missing values and data cleaning
- **Responsive Design**: Charts adapt to different screen sizes and data volumes

## Styling and Formatting
- **Consistent Color Schemes**: Predefined color palettes for data types and visualizations
- **Table Styling**: Color-coded table formatting based on data types
- **Export Functionality**: Downloadable pivot tables in various formats

# External Dependencies

## Core Libraries
- **Streamlit**: Web application framework for the user interface
- **Pandas**: Data manipulation and analysis library
- **NumPy**: Numerical computing support for advanced operations
- **Plotly**: Interactive visualization library (plotly.express and plotly.graph_objects)
- **SciPy**: Statistical analysis and scientific computing
- **XlsxWriter & OpenPyXL**: Excel export functionality with formatting
- **Requests**: HTTP library for downloading CSV files from URLs
- **Validators**: URL validation library for secure external data loading

## Python Standard Library
- **io**: Input/output operations for file handling
- **datetime**: Date and time manipulation for temporal data detection

## Data Format Support
- **CSV Files**: Primary data input format with automatic encoding detection
- **Local File Upload**: Support for uploading CSV files from user's computer
- **URL Loading**: Direct loading of CSV files from external URLs with robust error handling
- **Public Datasets**: Integration with example datasets for testing and learning
- **Export Formats**: Support for downloading processed data in multiple formats

The application operates as a standalone enterprise system without external APIs, databases, or cloud services, featuring:

## New Features Added (August 2025)
- **Data Cleaning Module**: Automated missing value detection and cleaning with multiple methods (mean, median, mode, interpolation, custom values)
- **Advanced Analytics**: Correlation analysis, statistical summaries, and multivariate analysis capabilities
- **Enhanced Visualizations**: Data sampling controls, improved chart options, and flexible data view controls
- **Professional UI**: Enterprise-grade styling with neutral color scheme, custom CSS, and modular navigation
- **Improved Export**: Enhanced Excel export with multiple sheets, formatting, and metadata
- **Head/Tail Options**: Flexible data preview and analysis options throughout the application
- **Performance Optimization**: Smart data sampling for large datasets to maintain responsiveness
- **URL Data Loading**: Support for loading CSV files directly from external URLs with validation and error handling
- **Dual Input Methods**: Tabbed interface for both local file upload and remote URL loading with example datasets
- **Enhanced Navigation**: Button-based navigation without dropdowns, detailed explanations for every concept
- **User-Friendly Design**: Comprehensive explanations, recommendation systems, and step-by-step guidance for non-technical users

This makes it suitable for professional business intelligence and data analysis workflows in corporate environments.