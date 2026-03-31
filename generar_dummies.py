import pandas as pd
import random
import os

# 1. Detectar la carpeta exacta donde está guardado este script (.py)
ruta_carpeta = os.path.dirname(os.path.abspath(__file__))

def generar_alumnos():
    alumnos = []
    for i in range(1, 101):
        nombre = f"ALUMNO DE PRUEBA {i}"
        curp = f"PRUEBA{100000 + i}HGRXXX{i%10}"
        
        c1 = round(random.uniform(5.0, 10.0), 1)
        c2 = round(random.uniform(5.0, 10.0), 1)
        c3 = round(random.uniform(5.0, 10.0), 1)
        c4 = round(random.uniform(5.0, 10.0), 1)
        
        observaciones = random.choice(["", "REQUIERE APOYO EN LECTURA", "EXCELENTE DESEMPEÑO", "FALTA PARTICIPACIÓN", "BUENA COMPRENSIÓN"])
        faltas = random.choices(["", "1", "2", "3", "5"], weights=[60, 20, 10, 5, 5], k=1)[0]
        
        alumnos.append([
            i, "12DPRXXXXC", "Matutino", "1er. A", "Evaluaciones parciales", "2do Periodo", 
            nombre, curp, observaciones, c1, c2, c3, c4, faltas
        ])
    return alumnos

columnas = [
    "No", "CCT", "Turno", "Grupo", "Captura", "Periodo", 
    "NombreCompleto", "CURP", "Observaciones GENERALES", 
    "LENGUAJES", "SABERES Y PENSAMIENTO CIENTÍFICO", 
    "ÉTICA, NATURALEZA Y SOCIEDADES", "DE LO HUMANO Y LO COMUNITARIO", "Inasistencias por periodo"
]

df_alumnos = pd.DataFrame(generar_alumnos(), columns=columnas)

# --- 2. Unir la ruta de la carpeta con el nombre del archivo al guardar ---

# Dummy 1-A
df_1A = df_alumnos.copy()
df_1A["Inasistencias por periodo"] = "" 
ruta_1A = os.path.join(ruta_carpeta, "dummy_1A_calificaciones.xlsx")
df_1A.to_excel(ruta_1A, index=False)

# Dummy 4-A Observaciones
df_4A = df_alumnos.copy()
df_4A["Grupo"] = "4to. A"
df_4A["Inasistencias por periodo"] = ""
ruta_4A = os.path.join(ruta_carpeta, "dummy_4A_observaciones.xlsx")
df_4A.to_excel(ruta_4A, index=False)

# Dummy 4-A Inasistencias
df_faltas = df_alumnos.copy()
df_faltas["Grupo"] = "4to. A"
ruta_faltas = os.path.join(ruta_carpeta, "dummy_4A_inasistencias.xlsx")
df_faltas.to_excel(ruta_faltas, index=False)

print(f"✅ ¡Archivos Dummy creados con éxito!")
print(f"📂 Revisa en esta carpeta exacta: {ruta_carpeta}")