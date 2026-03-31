# 🤖 Automatización de Captura de Datos (Plataforma PASEG)

## 📌 Descripción del Proyecto
Este proyecto consiste en un conjunto de scripts desarrollados en Python diseñados para automatizar la extracción de datos desde hojas de cálculo (Excel) y su posterior captura masiva en la plataforma web gubernamental PASEG (Secretaría de Educación Guerrero). 

El objetivo principal fue eliminar la carga operativa de la captura manual, reduciendo horas de trabajo administrativo a tan solo minutos y minimizando drásticamente el margen de error humano al procesar calificaciones, inasistencias y observaciones de los alumnos.

## 🛠️ Tecnologías y Librerías Utilizadas
* **Python 3.x**
* **Selenium WebDriver:** Para la navegación, localización dinámica de elementos (XPath/CSS Selectors) y automatización del navegador web.
* **OpenPyXL:** Para la lectura estructurada de datos desde archivos `.xlsx`.
* **Pandas:** Utilizado para la generación automatizada de datos sintéticos de prueba (Synthetic Data).
* **WebDriver Manager:** Para la gestión dinámica y actualización automática del driver de Google Chrome.

## ⚙️ Características Principales
1. **Captura Dinámica:** Identificación de alumnos en la plataforma web mediante XPath dinámico ignorando acentos y variaciones de espaciado.
2. **Lógica de Redondeo Personalizada:** Implementación de reglas de negocio específicas (ej. decimales `>= 0.6` suben al entero próximo).
3. **Manejo de Excepciones (Error Handling):** Bloques `try-except` para garantizar que la ejecución no se detenga si un alumno no es encontrado o si faltan datos en el Excel.
4. **Intervención Manual Estratégica:** El script pausa su ejecución para permitir el login manual del usuario por motivos de seguridad, retomando el control total una vez dentro del portal.
5. **Protección de Datos (Sanitización):** Implementación de scripts secundarios para generar sets de datos sintéticos, protegiendo la privacidad y la información real de los estudiantes de acuerdo con las mejores prácticas de seguridad.

## 📂 Estructura de Archivos
* `captura_automatica.py`: Script base para el vaciado masivo de calificaciones por grupo.
* `captura_inasistencias.py`: Módulo especializado en el mapeo e inyección de registros de inasistencia.
* `captura_4A_observaciones.py`: Script avanzado que no solo inyecta calificaciones, sino que interactúa con modales dinámicos del DOM para guardar observaciones de texto personalizadas por materia.
* `generar_dummies.py`: Script auxiliar que utiliza Pandas para crear bases de datos sintéticas con 100 alumnos ficticios para pruebas de desarrollo.
* `dummy_1A_calificaciones.xlsx` / `dummy_4A_observaciones.xlsx` / `dummy_4A_inasistencias.xlsx`: Archivos de prueba generados automáticamente con la estructura exacta requerida por el sistema. *(Por normativas de privacidad, no se exponen los datos reales).*

## 🚀 Cómo ejecutarlo
1. Clona este repositorio.
2. Instala las dependencias necesarias: `pip install selenium openpyxl webdriver-manager pandas`
3. (Opcional) Ejecuta `generar_dummies.py` si deseas recrear los archivos Excel de prueba desde cero.
4. Ejecuta cualquiera de los tres scripts principales de captura y sigue las instrucciones en la consola para iniciar la automatización.

---
*Desarrollado por José Alberto Vázquez Eugenio*