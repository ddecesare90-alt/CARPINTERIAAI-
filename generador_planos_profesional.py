import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np

def generar_plano_tecnico(diseno, nombre_archivo='plano_tecnico.png'):
    """
    Genera un plano técnico profesional con 4 vistas
    
    Args:
        diseno (dict): Diseño del sistema paramétrico
        nombre_archivo (str): Nombre del archivo a guardar
    """
    # Crear figura grande
    fig = plt.figure(figsize=(20, 14))
    fig.suptitle(f'PLANO TÉCNICO - {diseno["tipo"].upper()}', 
                 fontsize=20, fontweight='bold', y=0.98)
    
    # Extraer dimensiones
    dims = diseno['dimensiones']
    alto = dims['alto_total']
    ancho = dims['ancho_total']
    prof = dims['profundidad']
    
    # Crear 4 subplots
    ax1 = plt.subplot(2, 2, 1)  # Vista frontal
    ax2 = plt.subplot(2, 2, 2)  # Vista lateral
    ax3 = plt.subplot(2, 2, 3)  # Vista superior
    ax4 = plt.subplot(2, 2, 4)  # Información técnica
    
    # ============================================
    # VISTA FRONTAL (frente)
    # ============================================
    ax1.set_title('VISTA FRONTAL', fontsize=14, fontweight='bold', pad=20)
    ax1.set_xlim(-200, ancho + 200)
    ax1.set_ylim(-200, alto + 200)
    ax1.set_aspect('equal')
    ax1.grid(True, alpha=0.3)
    
    # Dibujar contorno exterior
    rect_exterior = Rectangle((0, 0), ancho, alto, 
                              fill=False, edgecolor='black', linewidth=3)
    ax1.add_patch(rect_exterior)
    
    # Dibujar zócalo
    from reglas_carpinteria import ALTURA_ZOCALO
    zocalo = Rectangle((0, 0), ancho, ALTURA_ZOCALO,
                       fill=True, facecolor='#8B4513', alpha=0.3)
    ax1.add_patch(zocalo)
    ax1.text(ancho/2, ALTURA_ZOCALO/2, 'ZÓCALO', 
             ha='center', va='center', fontsize=8)
    
    # Dibujar divisiones verticales
    num_secciones = diseno['estructura']['secciones']
    ancho_seccion = diseno['estructura']['ancho_seccion']
    
    for i in range(1, num_secciones):
        x_division = i * ancho_seccion
        ax1.plot([x_division, x_division], [0, alto], 
                'b-', linewidth=2, alpha=0.7)
    
    # Dibujar elementos internos de cada sección
    for seccion in diseno['secciones']:
        num_sec = seccion['numero']
        x_inicio = (num_sec - 1) * ancho_seccion
        x_centro = x_inicio + ancho_seccion / 2
        
        for elemento in seccion['elementos']:
            tipo_elem = elemento['tipo']
            
            if tipo_elem == 'barra_colgar':
                y_pos = elemento['posicion_y']
                altura_elem = elemento['altura']
                # Dibujar barra
                ax1.plot([x_inicio + 100, x_inicio + ancho_seccion - 100],
                        [y_pos + altura_elem - 100, y_pos + altura_elem - 100],
                        'r-', linewidth=4)
                ax1.text(x_centro, y_pos + altura_elem/2, 'BARRA\nCOLGAR',
                        ha='center', va='center', fontsize=9, 
                        bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.5))
            
            elif tipo_elem == 'cajones':
                cant = elemento['cantidad']
                y_base = elemento.get('posicion_y', ALTURA_ZOCALO)
                altura_total = elemento['altura_total']
                altura_cajon = altura_total / cant
                
                for j in range(cant):
                    y_cajon = y_base + j * altura_cajon
                    cajon_rect = Rectangle((x_inicio + 20, y_cajon + 10),
                                          ancho_seccion - 40, altura_cajon - 20,
                                          fill=False, edgecolor='green', linewidth=2)
                    ax1.add_patch(cajon_rect)
                    ax1.text(x_centro, y_cajon + altura_cajon/2, f'CAJÓN {j+1}',
                            ha='center', va='center', fontsize=8)
            
            elif tipo_elem == 'estantes':
                cant = elemento['cantidad']
                separacion = elemento['separacion']
                y_base = ALTURA_ZOCALO + 100
                
                for j in range(cant):
                    y_estante = y_base + j * separacion
                    ax1.plot([x_inicio + 20, x_inicio + ancho_seccion - 20],
                            [y_estante, y_estante],
                            'g-', linewidth=2)
                    if j == 0:
                        ax1.text(x_centro, y_estante - 50, 'ESTANTES',
                                ha='center', fontsize=8,
                                bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.5))
    
    # Cotas horizontales (ancho total)
    y_cota = alto + 100
    ax1.annotate('', xy=(ancho, y_cota), xytext=(0, y_cota),
                arrowprops=dict(arrowstyle='<->', lw=2, color='red'))
    ax1.text(ancho/2, y_cota + 30, f'{ancho:.0f} mm',
            ha='center', fontsize=12, fontweight='bold', color='red')
    
    # Cotas verticales (altura total)
    x_cota = ancho + 100
    ax1.annotate('', xy=(x_cota, alto), xytext=(x_cota, 0),
                arrowprops=dict(arrowstyle='<->', lw=2, color='red'))
    ax1.text(x_cota + 30, alto/2, f'{alto:.0f} mm',
            ha='center', va='center', rotation=90, fontsize=12, 
            fontweight='bold', color='red')
    
    # Cotas de secciones
    y_cota_sec = -100
    for i in range(num_secciones):
        x_inicio = i * ancho_seccion
        x_fin = (i + 1) * ancho_seccion
        x_medio = (x_inicio + x_fin) / 2
        ax1.annotate('', xy=(x_fin, y_cota_sec), xytext=(x_inicio, y_cota_sec),
                    arrowprops=dict(arrowstyle='<->', lw=1.5, color='blue'))
        ax1.text(x_medio, y_cota_sec - 30, f'{ancho_seccion:.0f}',
                ha='center', fontsize=9, color='blue')
    
    # ============================================
    # VISTA LATERAL (perfil)
    # ============================================
    ax2.set_title('VISTA LATERAL', fontsize=14, fontweight='bold', pad=20)
    ax2.set_xlim(-100, prof + 100)
    ax2.set_ylim(-200, alto + 200)
    ax2.set_aspect('equal')
    ax2.grid(True, alpha=0.3)
    
    # Dibujar perfil
    rect_lateral = Rectangle((0, 0), prof, alto,
                            fill=False, edgecolor='black', linewidth=3)
    ax2.add_patch(rect_lateral)
    
    # Zócalo
    zocalo_lat = Rectangle((0, 0), prof, ALTURA_ZOCALO,
                           fill=True, facecolor='#8B4513', alpha=0.3)
    ax2.add_patch(zocalo_lat)
    
    # Cotas
    y_cota = alto + 100
    ax2.annotate('', xy=(prof, y_cota), xytext=(0, y_cota),
                arrowprops=dict(arrowstyle='<->', lw=2, color='red'))
    ax2.text(prof/2, y_cota + 30, f'{prof:.0f} mm',
            ha='center', fontsize=12, fontweight='bold', color='red')
    
    x_cota = prof + 50
    ax2.annotate('', xy=(x_cota, alto), xytext=(x_cota, 0),
                arrowprops=dict(arrowstyle='<->', lw=2, color='red'))
    ax2.text(x_cota + 30, alto/2, f'{alto:.0f} mm',
            ha='center', va='center', rotation=90, fontsize=12,
            fontweight='bold', color='red')
    
    # ============================================
    # VISTA SUPERIOR (planta)
    # ============================================
    ax3.set_title('VISTA SUPERIOR', fontsize=14, fontweight='bold', pad=20)
    ax3.set_xlim(-200, ancho + 200)
    ax3.set_ylim(-100, prof + 100)
    ax3.set_aspect('equal')
    ax3.grid(True, alpha=0.3)
    
    # Dibujar planta
    rect_superior = Rectangle((0, 0), ancho, prof,
                             fill=True, facecolor='lightgray', 
                             edgecolor='black', linewidth=3, alpha=0.3)
    ax3.add_patch(rect_superior)
    
    # Divisiones
    for i in range(1, num_secciones):
        x_division = i * ancho_seccion
        ax3.plot([x_division, x_division], [0, prof],
                'b--', linewidth=2, alpha=0.7)
    
    # Cotas
    y_cota = prof + 50
    ax3.annotate('', xy=(ancho, y_cota), xytext=(0, y_cota),
                arrowprops=dict(arrowstyle='<->', lw=2, color='red'))
    ax3.text(ancho/2, y_cota + 20, f'{ancho:.0f} mm',
            ha='center', fontsize=12, fontweight='bold', color='red')
    
    x_cota = ancho + 100
    ax3.annotate('', xy=(x_cota, prof), xytext=(x_cota, 0),
                arrowprops=dict(arrowstyle='<->', lw=2, color='red'))
    ax3.text(x_cota + 30, prof/2, f'{prof:.0f} mm',
            ha='center', va='center', rotation=90, fontsize=12,
            fontweight='bold', color='red')
    
    # ============================================
    # INFORMACIÓN TÉCNICA
    # ============================================
    ax4.axis('off')
    ax4.set_xlim(0, 10)
    ax4.set_ylim(0, 10)
    
    info_text = f"""
ESPECIFICACIONES TÉCNICAS

DIMENSIONES GENERALES:
  • Alto total: {alto:.0f} mm ({alto/1000:.2f} m)
  • Ancho total: {ancho:.0f} mm ({ancho/1000:.2f} m)
  • Profundidad: {prof:.0f} mm ({prof/1000:.2f} m)

ESTRUCTURA:
  • Divisiones verticales: {diseno['estructura']['divisiones']}
  • Número de secciones: {num_secciones}
  • Ancho por sección: {ancho_seccion:.0f} mm

DISTRIBUCIÓN:
"""
    
    # Agregar info de cada sección
    for seccion in diseno['secciones']:
        num = seccion['numero']
        info_text += f"\n  Sección {num}:"
        for elemento in seccion['elementos']:
            tipo = elemento['tipo']
            if tipo == 'barra_colgar':
                info_text += f"\n    - Barra para colgar (h: {elemento['altura']:.0f}mm)"
            elif tipo == 'cajones':
                info_text += f"\n    - {elemento['cantidad']} cajones"
            elif tipo == 'estantes':
                info_text += f"\n    - {elemento['cantidad']} estantes"
    
    # Puertas
    if diseno.get('puertas'):
        puertas = diseno['puertas']
        info_text += f"\n\nPUERTAS:"
        info_text += f"\n  • Tipo: {puertas['tipo']}"
        info_text += f"\n  • Cantidad: {puertas['cantidad']}"
        info_text += f"\n  • Ancho c/u: {puertas['ancho_cada_una']:.0f} mm"
    
    # Acabado
    if diseno.get('acabado'):
        acabado = diseno['acabado']
        info_text += f"\n\nACABADO:"
        info_text += f"\n  • Material: {acabado['material']}"
        info_text += f"\n  • Color: {acabado['color']}"
    
    ax4.text(0.1, 9, info_text, fontsize=10, verticalalignment='top',
            family='monospace', bbox=dict(boxstyle='round', 
            facecolor='wheat', alpha=0.5))
    
    # Guardar
    plt.tight_layout()
    plt.savefig(nombre_archivo, dpi=150, bbox_inches='tight')
    print(f"\n✅ Plano técnico guardado: {nombre_archivo}")
    plt.close()
    
    return nombre_archivo


# =====================================================
# TEST DEL MÓDULO
# =====================================================

if __name__ == "__main__":
    from sistema_parametrico import disenar_mueble
    
    print("="*60)
    print("GENERADOR DE PLANOS PROFESIONAL - TEST")
    print("="*60)
    
    # Test: Generar plano de un placard
    print("\nGenerando diseño...")
    diseno = disenar_mueble("Placard blanco de 3m x 2.5m con puertas corredizas")
    
    print("\nGenerando plano técnico...")
    archivo = generar_plano_tecnico(diseno, 'test_plano_profesional.png')
    
    print("\n" + "="*60)
    print("✅ Plano generado correctamente")
    print(f"   Archivo: {archivo}")
    print("="*60)