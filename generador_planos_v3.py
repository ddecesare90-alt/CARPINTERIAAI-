import matplotlib
matplotlib.use('Agg')  # Backend sin GUI - CRÍTICO para Flask
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
import numpy as np
from datetime import datetime

class GeneradorPlanosV3:
    """Genera planos técnicos profesionales con interior detallado"""
    
    def __init__(self):
        plt.rcParams['font.family'] = 'monospace'
        plt.rcParams['font.size'] = 8
    
    def generar_plano_placard(self, ancho_cm, alto_cm, prof_cm, cant_puertas, color, distribucion_interna, filepath):
        """
        Genera plano técnico completo con distribución interna
        
        Args:
            ancho_cm: Ancho total en cm
            alto_cm: Alto total en cm
            prof_cm: Profundidad en cm
            cant_puertas: Cantidad de puertas
            color: Color del mueble
            distribucion_interna: Dict con la distribución interna
            filepath: Ruta donde guardar
        """
        
        # Crear figura con 4 subplots
        fig = plt.figure(figsize=(20, 12))
        fig.patch.set_facecolor('white')
        
        # VISTA 1: Interior frontal (sin puertas) - PRINCIPAL
        ax1 = plt.subplot(2, 2, 1)
        self._dibujar_interior_frontal(ax1, ancho_cm, alto_cm, distribucion_interna)
        
        # VISTA 2: Puertas (vista frontal con puertas)
        ax2 = plt.subplot(2, 2, 2)
        self._dibujar_vista_puertas(ax2, ancho_cm, alto_cm, cant_puertas)
        
        # VISTA 3: Corte lateral (sección)
        ax3 = plt.subplot(2, 2, 3)
        self._dibujar_corte_lateral(ax3, prof_cm, alto_cm, distribucion_interna)
        
        # VISTA 4: Planta (vista superior)
        ax4 = plt.subplot(2, 2, 4)
        self._dibujar_planta_detallada(ax4, ancho_cm, prof_cm, distribucion_interna)
        
        # Título y metadatos
        fig.suptitle('PLANO TÉCNICO COMPLETO - PLACARD', 
                    fontsize=18, fontweight='bold', y=0.98)
        
        fecha = datetime.now().strftime("%d/%m/%Y")
        fig.text(0.02, 0.01, f'CARPINTERO AI | {fecha} | Material: Melamina 18mm {color.upper()}',
                fontsize=9, style='italic')
        
        specs = f'DIMENSIONES: {ancho_cm}cm × {alto_cm}cm × {prof_cm}cm | PUERTAS: {cant_puertas} corredizas'
        fig.text(0.5, 0.01, specs, fontsize=9, ha='center', fontweight='bold')
        
        plt.tight_layout(rect=[0, 0.02, 1, 0.97])
        plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
        plt.close()
        
        return filepath
    
    def _dibujar_interior_frontal(self, ax, ancho, alto, dist):
        """Dibuja vista frontal del interior SIN puertas"""
        ax.set_aspect('equal')
        ax.set_title('VISTA INTERIOR FRONTAL (sin puertas)', fontweight='bold', pad=15, fontsize=11)
        
        # Marco exterior
        rect = Rectangle((0, 0), ancho, alto, linewidth=2.5, 
                         edgecolor='black', facecolor='#f8f9fa')
        ax.add_patch(rect)
        
        # Divisiones verticales
        cant_divisiones = dist['divisiones_verticales']
        ancho_seccion = ancho / (cant_divisiones + 1)
        
        for i in range(1, cant_divisiones + 1):
            x = i * ancho_seccion
            ax.plot([x, x], [0, alto], 'k-', linewidth=2)
            # Etiqueta de sección
            ax.text(x - ancho_seccion/2, alto + 5, f'SECCIÓN {i}', 
                   ha='center', fontsize=8, fontweight='bold')
        
        # Estantes horizontales en cada sección
        for seccion in range(cant_divisiones + 1):
            x_inicio = seccion * ancho_seccion
            x_fin = (seccion + 1) * ancho_seccion
            
            # Estantes según distribución
            if seccion < len(dist['estantes_por_seccion']):
                estantes = dist['estantes_por_seccion'][seccion]
                for estante_y in estantes:
                    ax.plot([x_inicio + 1, x_fin - 1], [estante_y, estante_y], 
                           'k-', linewidth=1.5)
                    # Cota del estante
                    ax.text(x_inicio + 3, estante_y + 3, f'{estante_y}cm', 
                           fontsize=7, style='italic')
            
            # Barras para colgar ropa
            if seccion in dist['barras_colgar']:
                y_barra = dist['barras_colgar'][seccion]
                ax.plot([x_inicio + 5, x_fin - 5], [y_barra, y_barra],
                       'b-', linewidth=3, alpha=0.7)
                # Símbolo de barra
                ax.plot([x_inicio + 5, x_inicio + 5], [y_barra - 2, y_barra + 2],
                       'b-', linewidth=2)
                ax.plot([x_fin - 5, x_fin - 5], [y_barra - 2, y_barra + 2],
                       'b-', linewidth=2)
                ax.text((x_inicio + x_fin)/2, y_barra - 8, 'BARRA COLGAR',
                       ha='center', fontsize=7, color='blue', fontweight='bold')
            
            # Cajones
            if seccion in dist['cajones']:
                cajones_info = dist['cajones'][seccion]
                for cajon_y, cajon_h in cajones_info:
                    rect_cajon = Rectangle((x_inicio + 2, cajon_y), 
                                          x_fin - x_inicio - 4, cajon_h,
                                          linewidth=1, edgecolor='red', 
                                          facecolor='#ffe6e6', alpha=0.5)
                    ax.add_patch(rect_cajon)
                    # Manija del cajón
                    cx = (x_inicio + x_fin) / 2
                    cy = cajon_y + cajon_h / 2
                    circ = Circle((cx, cy), 1, facecolor='red', edgecolor='darkred')
                    ax.add_patch(circ)
                    ax.text(x_fin - 8, cajon_y + cajon_h/2, f'CAJÓN {cajon_h}cm',
                           fontsize=7, color='darkred', va='center')
        
        # Acotaciones principales
        self._acotar_horizontal(ax, 0, ancho, -20, f'{ancho} cm', fontsize=10)
        self._acotar_vertical(ax, ancho + 20, 0, alto, f'{alto} cm', fontsize=10)
        
        # Líneas de referencia
        ax.axhline(y=0, color='gray', linewidth=0.5, linestyle='--', alpha=0.3)
        ax.axhline(y=alto, color='gray', linewidth=0.5, linestyle='--', alpha=0.3)
        
        ax.set_xlim(-30, ancho + 40)
        ax.set_ylim(-30, alto + 30)
        ax.axis('off')
    
    def _dibujar_vista_puertas(self, ax, ancho, alto, cant_puertas):
        """Dibuja vista frontal CON puertas cerradas"""
        ax.set_aspect('equal')
        ax.set_title('VISTA FRONTAL - PUERTAS CERRADAS', fontweight='bold', pad=15, fontsize=11)
        
        # Marco exterior
        rect = Rectangle((0, 0), ancho, alto, linewidth=2.5,
                        edgecolor='black', facecolor='#e8e8e8')
        ax.add_patch(rect)
        
        # Dividir en puertas
        ancho_puerta = ancho / cant_puertas
        
        for i in range(cant_puertas):
            x = i * ancho_puerta
            
            # Borde de puerta
            rect_puerta = Rectangle((x + 1, 1), ancho_puerta - 2, alto - 2,
                                   linewidth=1.5, edgecolor='#666',
                                   facecolor='#f5f5f5', alpha=0.8)
            ax.add_patch(rect_puerta)
            
            # Marco interior decorativo
            margen = 8
            rect_marco = Rectangle((x + margen, margen), 
                                  ancho_puerta - 2*margen, alto - 2*margen,
                                  linewidth=1, edgecolor='#999',
                                  facecolor='none', linestyle='--')
            ax.add_patch(rect_marco)
            
            # Manija (en el borde de cada puerta)
            if i % 2 == 0:  # Puertas impares, manija a la derecha
                mx = x + ancho_puerta - 5
            else:  # Puertas pares, manija a la izquierda
                mx = x + 5
            
            my = alto / 2
            # Manija moderna (rectángulo vertical)
            rect_manija = Rectangle((mx - 0.8, my - 6), 1.6, 12,
                                   facecolor='#333', edgecolor='black', linewidth=0.5)
            ax.add_patch(rect_manija)
            
            # Etiqueta de puerta
            ax.text(x + ancho_puerta/2, alto + 8, f'PUERTA {i+1}',
                   ha='center', fontsize=8, fontweight='bold')
            ax.text(x + ancho_puerta/2, -12, f'{ancho_puerta:.0f}cm',
                   ha='center', fontsize=8, style='italic')
        
        # Línea de división entre puertas
        for i in range(1, cant_puertas):
            x = i * ancho_puerta
            ax.plot([x, x], [0, alto], 'k-', linewidth=2, alpha=0.7)
        
        # Acotaciones
        self._acotar_horizontal(ax, 0, ancho, -25, f'{ancho} cm TOTAL', fontsize=9)
        self._acotar_vertical(ax, ancho + 15, 0, alto, f'{alto} cm', fontsize=9)
        
        # Indicador de sistema corredizo
        ax.text(ancho/2, alto + 18, '⟷ SISTEMA CORREDIZO ⟷',
               ha='center', fontsize=9, fontweight='bold', color='blue')
        
        ax.set_xlim(-35, ancho + 35)
        ax.set_ylim(-35, alto + 35)
        ax.axis('off')
    
    def _dibujar_corte_lateral(self, ax, prof, alto, dist):
        """Dibuja corte lateral mostrando profundidad"""
        ax.set_aspect('equal')
        ax.set_title('CORTE LATERAL (Sección A-A)', fontweight='bold', pad=15, fontsize=11)
        
        # Marco exterior
        rect = Rectangle((0, 0), prof, alto, linewidth=2.5,
                        edgecolor='black', facecolor='#f0f0f0')
        ax.add_patch(rect)
        
        # Fondo (línea punteada)
        ax.plot([2, 2], [0, alto], 'k--', linewidth=1.5, alpha=0.5)
        ax.text(2, alto + 5, 'FONDO', fontsize=7, ha='center')
        
        # Estantes (vista lateral - líneas horizontales)
        # Tomar estantes de la primera sección como referencia
        if dist['estantes_por_seccion']:
            estantes_ref = dist['estantes_por_seccion'][0]
            for estante_y in estantes_ref:
                # Línea del estante
                ax.plot([0, prof], [estante_y, estante_y], 'k-', linewidth=1.5)
                # Grosor del estante (18mm)
                rect_est = Rectangle((0, estante_y - 0.9), prof, 1.8,
                                    facecolor='#d0d0d0', edgecolor='black', linewidth=0.5)
                ax.add_patch(rect_est)
        
        # Barra para colgar (si existe)
        if dist['barras_colgar']:
            y_barra = list(dist['barras_colgar'].values())[0]
            # Barra vista de perfil
            circ1 = Circle((prof * 0.25, y_barra), 1.2, facecolor='#4a90e2', edgecolor='black')
            circ2 = Circle((prof * 0.75, y_barra), 1.2, facecolor='#4a90e2', edgecolor='black')
            ax.add_patch(circ1)
            ax.add_patch(circ2)
            ax.plot([prof * 0.25, prof * 0.75], [y_barra, y_barra],
                   'b-', linewidth=2.5)
            ax.text(prof/2, y_barra - 6, 'BARRA Ø25mm', fontsize=7, ha='center', color='blue')
        
        # Acotaciones
        self._acotar_horizontal(ax, 0, prof, -15, f'{prof} cm', fontsize=9)
        self._acotar_vertical(ax, prof + 12, 0, alto, f'{alto} cm', fontsize=9)
        
        # Indicadores
        ax.text(prof/2, -22, 'PROFUNDIDAD INTERIOR', ha='center', fontsize=8, fontweight='bold')
        
        ax.set_xlim(-20, prof + 25)
        ax.set_ylim(-30, alto + 20)
        ax.axis('off')
    
    def _dibujar_planta_detallada(self, ax, ancho, prof, dist):
        """Dibuja vista en planta con distribución interna"""
        ax.set_aspect('equal')
        ax.set_title('VISTA EN PLANTA (desde arriba)', fontweight='bold', pad=15, fontsize=11)
        
        # Marco exterior
        rect = Rectangle((0, 0), ancho, prof, linewidth=2.5,
                        edgecolor='black', facecolor='#f5f5f5')
        ax.add_patch(rect)
        
        # Fondo
        ax.plot([0, ancho], [2, 2], 'k-', linewidth=1.5)
        ax.text(ancho/2, 1, 'FONDO', ha='center', fontsize=7)
        
        # Divisiones verticales
        cant_divisiones = dist['divisiones_verticales']
        ancho_seccion = ancho / (cant_divisiones + 1)
        
        for i in range(1, cant_divisiones + 1):
            x = i * ancho_seccion
            ax.plot([x, x], [0, prof], 'k-', linewidth=2)
        
        # Puertas corredizas (en el frente, líneas gruesas)
        ax.plot([0, ancho], [0, 0], 'k-', linewidth=4, solid_capstyle='butt')
        ax.text(ancho/2, -6, 'PUERTAS CORREDIZAS', ha='center', fontsize=8, fontweight='bold')
        
        # Rieles superior e inferior
        ax.plot([0, ancho], [1, 1], 'b--', linewidth=1, alpha=0.5)
        ax.text(5, 3, 'RIEL SUP/INF', fontsize=6, color='blue', style='italic')
        
        # Acotaciones
        self._acotar_horizontal(ax, 0, ancho, -12, f'{ancho} cm', fontsize=9)
        self._acotar_vertical(ax, ancho + 12, 0, prof, f'{prof} cm', fontsize=9)
        
        # Indicar secciones
        for i in range(cant_divisiones + 1):
            x = i * ancho_seccion + ancho_seccion/2
            ax.text(x, prof/2, f'SEC\n{i+1}', ha='center', va='center',
                   fontsize=9, fontweight='bold', color='#666')
        
        ax.set_xlim(-20, ancho + 25)
        ax.set_ylim(-20, prof + 25)
        ax.axis('off')
    
    def _acotar_horizontal(self, ax, x1, x2, y, texto, fontsize=9):
        """Dibuja acotación horizontal profesional"""
        ax.plot([x1, x2], [y, y], 'k-', linewidth=1)
        ax.arrow(x1, y, 5, 0, head_width=2, head_length=2, fc='black', ec='black')
        ax.arrow(x2, y, -5, 0, head_width=2, head_length=2, fc='black', ec='black')
        ax.text((x1 + x2) / 2, y - 5, texto, ha='center', va='top',
               fontsize=fontsize, fontweight='bold', 
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='gray'))
    
    def _acotar_vertical(self, ax, x, y1, y2, texto, fontsize=9):
        """Dibuja acotación vertical profesional"""
        ax.plot([x, x], [y1, y2], 'k-', linewidth=1)
        ax.arrow(x, y1, 0, 5, head_width=2, head_length=2, fc='black', ec='black')
        ax.arrow(x, y2, 0, -5, head_width=2, head_length=2, fc='black', ec='black')
        ax.text(x + 5, (y1 + y2) / 2, texto, ha='left', va='center',
               fontsize=fontsize, fontweight='bold', rotation=90,
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white', edgecolor='gray'))


def calcular_distribucion_interna(ancho_cm, alto_cm):
    """
    Calcula una distribución interna inteligente del placard
    """
    # Dividir en secciones según ancho
    if ancho_cm < 150:
        divisiones = 0  # Sin divisiones
    elif ancho_cm < 250:
        divisiones = 1  # 1 división = 2 secciones
    else:
        divisiones = 2  # 2 divisiones = 3 secciones
    
    cant_secciones = divisiones + 1
    
    # Distribuir estantes por sección
    estantes_por_seccion = []
    barras_colgar = {}
    cajones = {}
    
    for i in range(cant_secciones):
        if i == 0:  # Primera sección: zona de colgar
            estantes_por_seccion.append([])
            barras_colgar[i] = alto_cm - 30  # Barra arriba
            # Cajones abajo
            cajones[i] = [(10, 20), (35, 20), (60, 20)]  # 3 cajones de 20cm
        elif i == cant_secciones - 1:  # Última sección: estantes
            estantes = [alto_cm * 0.33, alto_cm * 0.66]
            estantes_por_seccion.append(estantes)
        else:  # Secciones intermedias: mixto
            estantes_por_seccion.append([alto_cm * 0.5])
            barras_colgar[i] = alto_cm - 30
    
    return {
        'divisiones_verticales': divisiones,
        'estantes_por_seccion': estantes_por_seccion,
        'barras_colgar': barras_colgar,
        'cajones': cajones
    }


# Test
if __name__ == "__main__":
    gen = GeneradorPlanosV3()
    dist = calcular_distribucion_interna(300, 250)
    
    gen.generar_plano_placard(
        ancho_cm=300,
        alto_cm=250,
        prof_cm=60,
        cant_puertas=2,
        color="blanco",
        distribucion_interna=dist,
        filepath="plano_v3_test.png"
    )
    print("✅ Plano v3 generado: plano_v3_test.png")
    print(f"Distribución: {dist}")
