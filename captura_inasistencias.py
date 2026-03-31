import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time

def automatizar_inasistencias(ruta_excel):
    print(f"📄 Procesando archivo de inasistencias: {ruta_excel}")
    try:
        wb = openpyxl.load_workbook(ruta_excel, data_only=True)
        nombre_hoja = wb.sheetnames[0] 
        hoja = wb[nombre_hoja]
    except Exception as e:
        print(f"❌ Error al abrir el Excel: {e}")
        return

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get("https://pasegro.seg.gob.mx/PASEGGRO/") 

    print("\n" + "="*50)
    print("⏳ ACCIÓN REQUERIDA:")
    print("1. Inicia sesión en la plataforma.")
    print("2. Navega hasta la pestaña de INASISTENCIAS del grupo 4-A.")
    print("3. Regresa aquí y presiona ENTER cuando veas la lista en pantalla.")
    print("="*50)
    input("Presiona ENTER para comenzar...")

    print("🚀 Filtrando y vaciando inasistencias...\n")
    
    driver.switch_to.window(driver.window_handles[-1])
    alumnos_procesados = 0

    # --- ⚙️ CONFIGURACIÓN DE COLUMNAS ACTUALIZADA ---
    COL_NOMBRE = 'G'  
    COL_FALTAS = 'N'  # <--- Apuntando a la columna correcta (Inasistencias)

    for fila in range(2, hoja.max_row + 1):
        nombre_excel = hoja[f'{COL_NOMBRE}{fila}'].value
        
        # Saltamos encabezados o filas sin nombre
        if not nombre_excel or "TOTAL" in str(nombre_excel).upper() or "NOMBRE" in str(nombre_excel).upper() or "PERIODO" in str(nombre_excel).upper(): 
            continue

        # --- 🛑 FILTRO DE CELDAS VACÍAS ---
        faltas_raw = hoja[f'{COL_FALTAS}{fila}'].value
        
        # Si la celda está completamente vacía, saltamos al siguiente alumno
        if faltas_raw is None or str(faltas_raw).strip() == "":
            continue 

        nombre_limpio = str(nombre_excel).strip().upper()
        
        # Aseguramos que sea un número entero
        try:
            faltas = int(float(faltas_raw))
        except:
            continue # Si hay un texto raro en la celda, también lo ignoramos

        print(f"✔️ {nombre_limpio} | Faltas: {faltas} ->", end=" ", flush=True)

        try:
            xpath_fila = f"//tr[contains(translate(., 'áéíóúÁÉÍÓÚ', 'AEIOUAEIOU'), '{nombre_limpio}')]"
            fila_web = driver.find_element(By.XPATH, xpath_fila)
            
            inputs = fila_web.find_elements(By.CSS_SELECTOR, "input[type='text']")
            
            if len(inputs) >= 1:
                inputs[0].clear()
                inputs[0].send_keys(str(faltas))
                print(f"✅ Capturado", flush=True)
                alumnos_procesados += 1
                time.sleep(0.2)
            else:
                print(f"⚠️ No encontré la casilla de faltas")

        except Exception as e:
            print(f"❌ No encontrado en la web")

    print("\n" + "="*50)
    print(f"🎉 ¡Proceso terminado! Se capturaron {alumnos_procesados} inasistencias.")
    print("⚠️ IMPORTANTE: Recuerda darle clic al botón 'GUARDAR' GENERAL de la página.")
    print("="*50)
    
    input("\nPresiona ENTER para cerrar el navegador...")
    driver.quit()

if __name__ == "__main__":
    automatizar_inasistencias("dummy_4A_inasistencias.xlsx")
