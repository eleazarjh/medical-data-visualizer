# test_module.py - pruebas simples locales
import unittest
from medical_data_visualizer import draw_cat_plot, draw_heat_map

class MedicalVisualizerTests(unittest.TestCase):
    def test_draw_cat_plot_returns_figure(self):
        fig = draw_cat_plot()
        self.assertIsNotNone(fig)
        # figura debe ser un matplotlib.figure.Figure
        from matplotlib.figure import Figure
        self.assertIsInstance(fig, Figure)

    def test_draw_heat_map_returns_figure(self):
        fig = draw_heat_map()
        self.assertIsNotNone(fig)
        from matplotlib.figure import Figure
        self.assertIsInstance(fig, Figure)

if __name__ == "__main__":
    unittest.main()
