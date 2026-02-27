import undetected_chromedriver as uc
import time
import csv
import os
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- 1. LÓGICA DE PERSISTENCIA ---
def guardar_en_csv(producto, precio_texto):
    try:
        precio_limpio = "".join(filter(lambda x: x.isdigit() or x == '.', precio_texto.replace(',', '')))
        precio_num = float(precio_limpio)
        surtido, gastos, utilidad = precio_num * 0.40, precio_num * 0.10, precio_num * 0.50
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        archivo_nombre = 'historial_costos.csv'
        existe = os.path.isfile(archivo_nombre)
        with open(archivo_nombre, mode='a', newline='', encoding='utf-8') as archivo:
            writer = csv.writer(archivo)
            if not existe:
                writer.writerow(['Fecha', 'Producto', 'Precio_Base', 'Surtido_40', 'Gastos_10', 'Utilidad_50'])
            writer.writerow([fecha, producto, precio_num, surtido, gastos, utilidad])
        print(f"✅ ¡Dato de '{producto}' guardado! | Utilidad: ${utilidad:.2f}")
    except Exception as e:
        print(f"❌ Error en CSV: {e}")

# --- 2. FLUJO PRINCIPAL CON GESTIÓN DE BLOQUEO ---
def ejecutar_monitor_resiliente():
    productos = {
        "Aceite 1L Walmart": "https://www.walmart.com.mx/ip/aceite-vegetal-1l/00750105247001",
        "Aceite 20L Sam's": "https://www.sams.com.mx/ip/aceite-vegetal-member-s-mark-puro-de-soya-20-l/000210168"
    }

    driver = None
    try:
        print("🚀 Iniciando Py-Monitor (Modo Resiliente)...")
        options = uc.ChromeOptions()
        driver = uc.Chrome(version_main=145, options=options)
        driver.maximize_window()

        for nombre, url in productos.items():
            print(f"\n🔍 Consultando: {nombre}...")
            driver.get(url)
            
            # Verificación de bloqueo: ¿Aparece el botón de "Mantén presionado"?
            try:
                if "blocked" in driver.current_url or "Verifica tu identidad" in driver.page_source:
                    print(f"⚠️ ¡BLOQUEO DETECTADO en {nombre}!")
                    print("👉 POR FAVOR, MANTÉN PRESIONADO EL BOTÓN EN EL NAVEGADOR AHORA.")
                    # Esperamos hasta que la URL cambie (lo que significa que pasaste el reto)
                    WebDriverWait(driver, 60).until(lambda d: "blocked" not in d.current_url)
                    print("✅ Reto superado. Continuando...")
                    time.sleep(5)
            except:
                pass

            print("   ⏳ Esperando renderizado final (15 seg)...")
            time.sleep(15) 

            # Intentos de extracción
            intentos = [(By.CSS_SELECTOR, 'span[itemprop="price"]'), (By.CSS_SELECTOR, '.price-characteristic')]
            precio_encontrado = None
            
            for metodo, selector in intentos:
                try:
                    elemento = driver.find_element(metodo, selector)
                    if elemento.text and "$" in elemento.text:
                        precio_encontrado = elemento.text.split('\n')[0]
                        break
                except:
                    continue

            if precio_encontrado:
                guardar_en_csv(nombre, precio_encontrado)
            else:
                print(f"   ❌ No se encontró precio para {nombre}. Revisa la ventana.")

    except Exception as e:
        print(f"💥 Error crítico: {e}")
    finally:
        if driver:
            print("\n🏁 Proceso terminado. Cerrando en 20 seg.")
            time.sleep(20)
            driver.quit()

if __name__ == "__main__":
    ejecutar_monitor_resiliente()