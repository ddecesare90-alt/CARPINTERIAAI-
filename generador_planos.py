import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
from datetime import datetime

class GeneradorPlanos:
    """Genera planos técnicos estilo AutoCAD para muebles de carpintería"""
    
    def __init__(self):
        # Configuración estilo técnico
        plt.rcParams['font.family'] = 'monospace'
        plt.rcParams['font.size'] = 8
        
    def generar_plano_placard(self, ancho_cm, alto_cm, prof_cm, cant_puertas, color, filepath):
        """
        Genera plano técnico con 3 vistas ortogonales
        
        Args:
            ancho_cm: Ancho del placard en cm
            alto_cm: Alto del placard en cm  
            prof_cm: Profundidad del placard en cm
            cant_puertas: Cantidad de puertas
            color: Color del mueble
            filepath: Ruta donde guardar el plano
        """
        
        # Crear figura con 3 subplots (vistas)
        fig = plt.figure(figsize=(16, 10))
        fig.patch.set_facecolor('white')
        
        # Vista FRONTAL (izquierda)
        ax1 = plt.subplot(1, 3, 1)
        self._dibujar_vista_frontal(ax1, ancho_cm, alto_cm, cant_puertas)
        
        # Vista LATERAL (centro)
        ax2 = plt.subplot(1, 3, 2)
        self._dibujar_vista_lateral(ax2, prof_cm, alto_cm)
        
        # Vista PLANTA (derecha)
        ax3 = plt.subplot(1, 3, 3)
        self._dibujar_vista_planta(ax3, ancho_cm, prof_cm, cant_puertas)
        
        # Título general
        fig.suptitle('PLANO TÉCNICO - PLACARD', 
                    fontsize=16, fontweight='bold', y=0.98)
        
        # Info del proyecto
        fecha = datetime.now().strftime("%d/%m/%Y")
        fig.text(0.02, 0.02, f'CARPINTERO AI | Fecha: {fecha} | Material: Melamina 18mm {color.upper()}',
                fontsize=8, style='italic')
        
        # Especificaciones técnicas
        specs = f'DIMENSIONES: {ancho_cm}cm (ancho) x {alto_cm}cm (alto) x {prof_cm}cm (prof) | PUERTAS: {cant_puertas}'
        fig.text(0.5, 0.02, specs, fontsize=8, ha='center', style='italic')
        
        plt.tight_layout(rect=[0, 0.03, 1, 0.96])
        plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()
        
        return filepath
    
    def _dibujar_vista_frontal(self, ax, ancho, alto, cant_puertas):
        """Dibuja vista frontal del placard"""
        ax.set_aspect('equal')
        ax.set_title('VISTA FRONTAL', fontweight='bold', pad=10)
        
        # Marco exterior
        rect_exterior = patches.Rectangle((0, 0), ancho, alto, 
                                         linewidth=2, edgecolor='black', 
                                         facecolor='none')
        ax.add_patch(rect_exterior)
        
        # Divisiones de puertas
        ancho_puerta = ancho / cant_puertas
        for i in range(1, cant_puertas):
            x = i * ancho_puerta
            ax.plot([x, x], [0, alto], 'k-', linewidth=1.5)
        
        # Manijas (en el medio de cada puerta)
        for i in range(cant_puertas):
            x_centro = (i + 0.5) * ancho_puerta
            y_centro = alto / 2
            circulo = patches.Circle((x_centro, y_centro), 1.5, 
                                    facecolor='black', edgecolor='black')
            ax.add_patch(circulo)
        
        # Acotaciones
        self._acotar_horizontal(ax, 0, ancho, -15, f'{ancho} cm')
        self._acotar_vertical(ax, ancho + 15, 0, alto, f'{alto} cm')
        
        # Líneas de proyección
        ax.plot([0, 0], [-10, -5], 'k-', linewidth=0.5)
        ax.plot([ancho, ancho], [-10, -5], 'k-', linewidth=0.5)
        
        ax.set_xlim(-30, ancho + 30)
        ax.set_ylim(-25, alto + 30)
        ax.axis('off')
    
    def _dibujar_vista_lateral(self, ax, prof, alto):
        """Dibuja vista lateral del placard"""
        ax.set_aspect('equal')
        ax.set_title('VISTA LATERAL', fontweight='bold', pad=10)
        
        # Marco exterior
        rect = patches.Rectangle((0, 0), prof, alto,
                                linewidth=2, edgecolor='black',
                                facecolor='none')
        ax.add_patch(rect)
        
        # Divisiones internas (estantes ejemplo)
        estante_y = [alto * 0.33, alto * 0.66]
        for y in estante_y:
            ax.plot([0, prof], [y, y], 'k--', linewidth=1, alpha=0.5)
        
        # Acotaciones
        self._acotar_horizontal(ax, 0, prof, -15, f'{prof} cm')
        self._acotar_vertical(ax, prof + 10, 0, alto, f'{alto} cm')
        
        ax.set_xlim(-20, prof + 20)
        ax.set_ylim(-25, alto + 20)
        ax.axis('off')
    
    def _dibujar_vista_planta(self, ax, ancho, prof, cant_puertas):
        """Dibuja vista en planta (desde arriba)"""
        ax.set_aspect('equal')
        ax.set_title('VISTA EN PLANTA', fontweight='bold', pad=10)
        
        # Marco exterior
        rect = patches.Rectangle((0, 0), ancho, prof,
                                linewidth=2, edgecolor='black',
                                facecolor='lightgray', alpha=0.2)
        ax.add_patch(rect)
        
        # Líneas de puertas (cerradas)
        ancho_puerta = ancho / cant_puertas
        for i in range(cant_puertas):
            x = i * ancho_puerta
            # Puerta como línea en el borde
            ax.plot([x, x + ancho_puerta], [0, 0], 'k-', linewidth=3)
        
        # Acotaciones
        self._acotar_horizontal(ax, 0, ancho, -12, f'{ancho} cm')
        self._acotar_vertical(ax, ancho + 10, 0, prof, f'{prof} cm')
        
        ax.set_xlim(-20, ancho + 20)
        ax.set_ylim(-20, prof + 20)
        ax.axis('off')
    
    def _acotar_horizontal(self, ax, x1, x2, y, texto):
        """Dibuja acotación horizontal"""
        # Línea principal
        ax.plot([x1, x2], [y, y], 'k-', linewidth=1)
        
        # Flechas
        ax.arrow(x1, y, 5, 0, head_width=2, head_length=2, fc='black', ec='black')
        ax.arrow(x2, y, -5, 0, head_width=2, head_length=2, fc='black', ec='black')
        
        # Texto
        ax.text((x1 + x2) / 2, y - 5, texto, ha='center', va='top', 
               fontsize=9, fontweight='bold')
    
    def _acotar_vertical(self, ax, x, y1, y2, texto):
        """Dibuja acotación vertical"""
        # Línea principal
        ax.plot([x, x], [y1, y2], 'k-', linewidth=1)
        
        # Flechas
        ax.arrow(x, y1, 0, 5, head_width=2, head_length=2, fc='black', ec='black')
        ax.arrow(x, y2, 0, -5, head_width=2, head_length=2, fc='black', ec='black')
        
        # Texto (rotado)
        ax.text(x + 5, (y1 + y2) / 2, texto, ha='left', va='center',
               fontsize=9, fontweight='bold', rotation=90)


# Test
if __name__ == "__main__":
    gen = GeneradorPlanos()
    gen.generar_plano_placard(
        ancho_cm=300,
        alto_cm=250, 
        prof_cm=60,
        cant_puertas=2,
        color="blanco",
        filepath="plano_test.png"
    )
    print("Plano generado: plano_test.png")
