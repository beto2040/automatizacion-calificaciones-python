import openpyxl
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time

def redondear_director(valor):
    try:
        if valor is None or str(valor).strip() == "": return ""
        numero = float(valor)
        entero = int(numero)
        decimal = numero - entero
        return str(entero + 1) if decimal >= 0.6 else str(entero)
    except:
        return ""

def automatizar_captura_web(ruta_excel):
    print(f"📄 Procesando archivo: {ruta_excel}")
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
    print("3. Entra al grupo 4-A.")
    print("4. Regresa aquí y presiona ENTER.")
    print("="*50)
    input("Presiona ENTER para comenzar...")

    print("🚀 Vaciando calificaciones y observaciones (Modo Blindado)...\n")
    
    driver.switch_to.window(driver.window_handles[-1])
    alumnos_procesados = 0

    for fila in range(2, hoja.max_row + 1):
        nombre_excel = hoja[f'G{fila}'].value
        if not nombre_excel or "TOTAL" in str(nombre_excel).upper(): continue
        if "NOMBRE" in str(nombre_excel).upper() or "CCT" in str(nombre_excel).upper(): continue

        nombre_limpio = str(nombre_excel).strip().upper()
        
        c1 = redondear_director(hoja[f'J{fila}'].value)
        c2 = redondear_director(hoja[f'K{fila}'].value)
        c3 = redondear_director(hoja[f'L{fila}'].value)
        c4 = redondear_director(hoja[f'M{fila}'].value)
        
        observacion = hoja[f'I{fila}'].value

        if not c1: continue

        tiene_obs = "SÍ" if observacion and str(observacion).strip() != "" and str(observacion).strip().upper() != "NONE" else "NO"
        print(f"✔️ {nombre_limpio} | Obs: {tiene_obs} ->", end=" ", flush=True)

        try:
            xpath_fila = f"//tr[contains(translate(., 'áéíóúÁÉÍÓÚ', 'AEIOUAEIOU'), '{nombre_limpio}')]"
            fila_web = driver.find_element(By.XPATH, xpath_fila)
            inputs = fila_web.find_elements(By.CSS_SELECTOR, "input[type='text']")
            
            if len(inputs) >= 4:
                # 1. Calificaciones
                datos = [c1, c2, c3, c4]
                for i in range(4):
                    inputs[i].clear()
                    inputs[i].send_keys(datos[i])
                print(f"✅ Notas", end=" ", flush=True)
                
                # 2. Observaciones
                if tiene_obs == "SÍ":
                    obs_exitosas = 0
                    
                    # Ciclo de 4 materias
                    for num_materia in range(4):
                        try:
                            # Re-localizamos la fila para evitar que el DOM cambie
                            fila_actualizada = driver.find_element(By.XPATH, xpath_fila)
                            iconos_obs = fila_actualizada.find_elements(By.XPATH, ".//img[contains(@id, 'imgComments') or contains(@src, 'MasMensaje')]")
                            
                            if num_materia < len(iconos_obs):
                                # Abrir la ventanita
                                driver.execute_script("arguments[0].click();", iconos_obs[num_materia])
                                time.sleep(1.5) # Pausa crucial para que abra
                                
                                # Buscar el textarea visible y escribir
                                textareas = driver.find_elements(By.TAG_NAME, "textarea")
                                active_txt = None
                                for txt in textareas:
                                    if txt.is_displayed():
                                        active_txt = txt
                                        active_txt.clear()
                                        active_txt.send_keys(str(observacion))
                                        break
                                
                                # BÚSQUEDA DE FRANCOTIRADOR: Botón GUARDAR
                                # Buscamos todos los botones y enlaces del sistema
                                todos_botones = driver.find_elements(By.XPATH, "//button | //a | //input[@type='button' or @type='submit']")
                                
                                # Iteramos EN REVERSA (de abajo hacia arriba en la página)
                                for btn in reversed(todos_botones):
                                    texto_btn = btn.text.strip().upper() if btn.text else btn.get_attribute('value').strip().upper()
                                    if 'GUARDAR' in texto_btn and btn.is_displayed():
                                        driver.execute_script("arguments[0].click();", btn)
                                        break # Detener al encontrar el primero desde abajo
                                
                                obs_exitosas += 1
                                time.sleep(1.5) # Pausa para que se cierre la ventana

                                # BOTÓN DE PÁNICO: Si la ventana sigue abierta, la forzamos a cerrar
                                if active_txt and active_txt.is_displayed():
                                    for btn_c in reversed(todos_botones):
                                        texto_btn_c = btn_c.text.strip().upper() if btn_c.text else btn_c.get_attribute('value').strip().upper()
                                        if 'CERRAR' in texto_btn_c and btn_c.is_displayed():
                                            driver.execute_script("arguments[0].click();", btn_c)
                                            time.sleep(1)
                                            break
                                            
                        except Exception as e:
                            pass # Ignorar fallos de una materia y seguir con la otra
                            
                    print(f"| 📝 {obs_exitosas}/4 Obs. guardadas")
                else:
                    print("") 

                alumnos_procesados += 1
                
            else:
                print(f"⚠️ Faltan casillas en la web")

        except Exception as e:
            # Ahora si hay error, saltamos pero no se detiene todo el script
            print(f"❌ Error al interactuar con el alumno")

    print("\n" + "="*50)
    print(f"🎉 ¡Proceso terminado! Se procesaron {alumnos_procesados} alumnos del 4-A.")
    print("⚠️ IMPORTANTE: Recuerda darle clic al botón 'GUARDAR' GENERAL de la página.")
    print("="*50)
    
    input("\nPresiona ENTER para cerrar el navegador...")
    driver.quit()

if __name__ == "__main__":
    automatizar_captura_web("dummy_4A_observaciones.xlsx")