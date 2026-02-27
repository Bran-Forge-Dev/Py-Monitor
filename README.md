# Py-Monitor: Inteligencia de Negocios para K-Profit 🚀

Este proyecto es un motor de automatización desarrollado en **Python** para el monitoreo de costos de insumos en tiempo real. Está diseñado para optimizar la cadena de suministro de **K-tiras**, integrando lógica financiera y evasión de bloqueos en plataformas de e-commerce.

## 🛠️ Tecnologías Utilizadas
* **Python 3.13**
* **Selenium & Undetected Chromedriver**: Para navegación sigilosa y evasión de WAF (Web Application Firewall).
* **CSV**: Para persistencia de datos históricos.
* **Lógica 40-10-50**: Algoritmo propio para segregación automática de ingresos (Surtido, Gastos, Utilidad).

## 📈 Funcionalidades
- **Scraping Resiliente**: Extracción de precios en Walmart y Sam's Club superando retos de geolocalización.
- **Diagnóstico Automático**: Generación de capturas de pantalla en caso de fallos de red o bloqueos.
- **Análisis Financiero**: Cálculo automático de márgenes de utilidad por cada insumo detectado.

## 🚀 Instalación y Uso

1. Clonar el repositorio.
2. Crear un entorno virtual:
   ```bash
   python -m venv venv