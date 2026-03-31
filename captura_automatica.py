import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time

def redondear_director(valor):
    """Nueva regla: >= .6 sube, <= .5 baja al entero próximo."""
    try:
        if valor is None or str(valor).strip() == "": return ""
        numero = float(valor)
        entero = int(numero)
        decimal = numero - entero
        
        if decimal >= 0.6:
            return str(entero + 1)
        else:
            return str(entero)
    except:
        return ""

def automatizar_captura_web(ruta_excel):
    print(f"📄 Procesando: {ruta_excel}")
    try:
        wb = openpyxl.load_workbook(ruta_excel, data_only=True)
        nombre_hoja = next((n for n in wb.sheetnames if "calificaciones" in n.lower().strip()), "Calificaciones")
        hoja = wb[nombre_hoja]
    except Exception as e:
        print(f"❌ Error al abrir el Excel: {e}")
        return

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get("https://pasegro.seg.gob.mx/PASEGGRO/") 

    print("\n" + "="*50)
    print("⏳ ACCIÓN REQUERIDA:")
    print("1. Inicia sesión.")
    print("2. Abre la NUEVA PESTAÑA de Evaluaciones.")
    print("3. Entra al grupo 1-A.")
    print("4. Cuando veas la lista de alumnos, regresa aquí y presiona ENTER.")
    print("="*50)
    input("Presiona ENTER para comenzar la magia...")

    print("🚀 Vaciando calificaciones a velocidad de máquina...\n")
    
    # Nos movemos a la nueva pestaña
    driver.switch_to.window(driver.window_handles[-1])
    
    alumnos_procesados = 0

    for fila in range(2, hoja.max_row + 1):
        nombre_excel = hoja[f'G{fila}'].value
        if not nombre_excel or "TOTAL" in str(nombre_excel).upper(): continue
        
        if "NOMBRE" in str(nombre_excel).upper() or "CCT" in str(nombre_excel).upper():
            continue

        nombre_limpio = str(nombre_excel).strip().upper()
        
        # Extraemos y redondeamos solo las 4 materias
        c1 = redondear_director(hoja[f'J{fila}'].value)
        c2 = redondear_director(hoja[f'K{fila}'].value)
        c3 = redondear_director(hoja[f'L{fila}'].value)
        c4 = redondear_director(hoja[f'M{fila}'].value)

        # Si el alumno no tiene calificación en Lenguajes, lo saltamos
        if not c1: 
            continue

        print(f"✔️ Capturando: {nombre_limpio}", end="... ")

        try:
            xpath_fila = f"//tr[contains(translate(., 'áéíóúÁÉÍÓÚ', 'AEIOUAEIOU'), '{nombre_limpio}')]"
            fila_web = driver.find_element(By.XPATH, xpath_fila)
            
            # Buscamos solo los inputs de texto dentro de su fila
            inputs = fila_web.find_elements(By.CSS_SELECTOR, "input[type='text']")
            
            if len(inputs) >= 4:
                datos = [c1, c2, c3, c4]
                for i in range(4):
                    inputs[i].clear()
                    inputs[i].send_keys(datos[i])
                
                print(f"✅ Listo ({c1}, {c2}, {c3}, {c4})")
                alumnos_procesados += 1
                
                # Pausa muy cortita de medio segundo solo para que se vea el efecto
                time.sleep(0.5) 
            else:
                print(f"⚠️ Faltan casillas en la web")

        except Exception as e:
            print(f"❌ No encontrado en la web")

    print("\n" + "="*50)
    print(f"🎉 ¡Proceso terminado! Se capturaron {alumnos_procesados} alumnos.")
    print("⚠️ IMPORTANTE: Revisa en tu navegador que los números estén correctos.")
    print("💾 BUSCA EL BOTÓN 'GUARDAR' GENERAL EN LA PÁGINA Y DALE CLIC MANUALMENTE.")
    print("="*50)
    
    input("\nPresiona ENTER cuando hayas guardado para cerrar el navegador...")
    driver.quit()

if __name__ == "__main__":
    automatizar_captura_web("dummy_1A_calificaciones.xlsx")