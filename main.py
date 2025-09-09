# main.py
from medical_data_visualizer import draw_cat_plot, draw_heat_map

def main():
    print("Generando gráfico categórico (fig_cat)...")
    fig_cat = draw_cat_plot()
    print("Gráfico categórico generado.")

    print("Generando mapa de calor (fig_heat)...")
    fig_heat = draw_heat_map()
    print("Mapa de calor generado.")

    # Para entornos sin GUI (ej. Gitpod/CI) no mostramos; si quieres mostrar, descomenta:
    # import matplotlib.pyplot as plt
    # plt.show()

if __name__ == "__main__":
    main()
