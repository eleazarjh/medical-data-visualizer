# 🩺 Visualizador de Datos Médicos

Este proyecto forma parte del curso de **freeCodeCamp: Data Analysis with Python**.  
Se utiliza **Pandas**, **Matplotlib** y **Seaborn** para analizar y visualizar datos médicos de pacientes.

---

## 📊 Descripción del proyecto

El dataset `medical_examination.csv` contiene información de pacientes con medidas corporales, resultados de análisis y hábitos de vida.  

Con este proyecto se busca analizar la relación entre:
- Enfermedades cardíacas (`cardio`)
- Medidas corporales (`height`, `weight`, `BMI`)
- Marcadores sanguíneos (`cholesterol`, `gluc`)
- Estilos de vida (`smoke`, `alco`, `active`)

---

## 📂 Archivos del proyecto

- `main.py` → Punto de entrada del programa.
- `medical_data_visualizer.py` → Funciones principales para graficar.
- `test_module.py` → Pruebas unitarias (compatibles con freeCodeCamp).
- `requirements.txt` → Dependencias del proyecto.
- `medical_examination.csv` → Dataset de entrada.
- `catplot.png` → Gráfico categórico generado.
- `heatmap.png` → Mapa de calor generado.

---

## ⚙️ Instalación

Clonar el repositorio y crear un entorno virtual:

```bash
git clone https://github.com/tu-usuario/medical_data_visualizer.git
cd medical_data_visualizer
python -m venv .venv
source .venv/Scripts/activate   # En Windows
pip install -r requirements.txt

▶️ Uso

Ejecutar el script principal:

python main.py


Esto generará:

catplot.png → Comparación de estilos de vida y medidas con/sin enfermedad.

heatmap.png → Correlaciones entre variables médicas.

📸 Resultados esperados
Gráfico categórico

Mapa de calor

✅ Pruebas unitarias

Ejecutar las pruebas con:

python test_module.py

📚 Tecnologías usadas

Python 3.10+

Pandas

Matplotlib

Seaborn