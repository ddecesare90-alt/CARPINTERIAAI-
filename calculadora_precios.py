from calculadoras.despiece import CalculadorDespiece
from calculadoras.herrajes import CalculadorHerrajes

class CalculadoraPreciosCompleta:
    """Calcula el precio total del trabajo en pesos argentinos"""
    
    # PRECIOS BASE (actualizables)
    PRECIOS = {
        # Materiales por placa
        'melamina18_blanco': 45000,
        'melamina18_negro': 48000,
        'melamina18_roble': 46000,
        'melamina18_gris': 45500,
        
        # Servicios
        'flete': 25000,  # Flete ida y vuelta
        'mano_obra_dia': 50000,  # Por día de trabajo
        
        # Márgenes
        'margen_materiales': 1.30,  # 30% sobre materiales
        'margen_herrajes': 1.25,    # 25% sobre herrajes
    }
    
    def __init__(self):
        self.calc_despiece = CalculadorDespiece()
        self.calc_herrajes = CalculadorHerrajes()
        self.desglose = {}
    
    def calcular_precio_placard(self, ancho_cm, alto_cm, prof_cm, color, cant_puertas, barras_colgar=1):
        """
        Calcula precio total de un placard
        
        Args:
            ancho_cm: Ancho en cm
            alto_cm: Alto en cm
            prof_cm: Profundidad en cm  
            color: Color melamina
            cant_puertas: Cantidad de puertas
            barras_colgar: Cantidad de barras para colgar ropa
            
        Returns:
            dict con precio_total y desglose
        """
        
        # 1. CALCULAR MATERIALES (placas de melamina)
        costo_materiales = self._calcular_materiales(ancho_cm, alto_cm, prof_cm, color)
        
        # 2. CALCULAR HERRAJES
        self.calc_herrajes.calcular_para_placard(cant_puertas, barras_colgar)
        costo_herrajes_base = self.calc_herrajes.calcular_costo()
        costo_herrajes = int(costo_herrajes_base * self.PRECIOS['margen_herrajes'])
        
        # 3. CALCULAR MANO DE OBRA (según tamaño y complejidad)
        dias_trabajo = self._estimar_dias_trabajo(ancho_cm, alto_cm, cant_puertas)
        costo_mano_obra = int(self.PRECIOS['mano_obra_dia'] * dias_trabajo)
        
        # 4. FLETE
        costo_flete = self.PRECIOS['flete']
        
        # 5. TOTAL
        precio_total = costo_materiales + costo_herrajes + costo_mano_obra + costo_flete
        
        # Guardar desglose
        self.desglose = {
            'materiales': costo_materiales,
            'herrajes': costo_herrajes,
            'mano_obra': costo_mano_obra,
            'dias_trabajo': dias_trabajo,
            'flete': costo_flete,
            'total': precio_total
        }
        
        return {
            'precio_total': precio_total,
            'desglose': self.desglose
        }
    
    def _calcular_materiales(self, ancho, alto, prof, color):
        """Calcula costo de materiales (placas de melamina)"""
        
        # Agregar cortes según dimensiones del placard
        # Laterales (2 piezas)
        self.calc_despiece.agregar_corte("lateral", "melamina18", color, alto, prof, 2)
        
        # Techo y piso
        self.calc_despiece.agregar_corte("techo", "melamina18", color, ancho, prof, 1)
        self.calc_despiece.agregar_corte("piso", "melamina18", color, ancho, prof, 1)
        
        # Fondo
        self.calc_despiece.agregar_corte("fondo", "melamina18", color, alto, ancho, 1)
        
        # Divisiones internas (estimadas)
        cant_divisiones = max(1, int(ancho / 100))  # 1 división cada metro
        if cant_divisiones > 0:
            self.calc_despiece.agregar_corte("division", "melamina18", color, 
                                            alto - 4, prof, cant_divisiones)
        
        # Estantes (estimados)
        cant_estantes = max(2, int(alto / 80))  # 1 estante cada 80cm aprox
        self.calc_despiece.agregar_corte("estante", "melamina18", color,
                                        prof, ancho / (cant_divisiones + 1) - 2, 
                                        cant_estantes)
        
        # Calcular placas necesarias
        resumen = self.calc_despiece.obtener_resumen()
        
        # Calcular costo
        costo_total = 0
        for key, info in resumen['placas_necesarias'].items():
            precio_key = f"{info['material']}_{info['color']}"
            precio_placa = self.PRECIOS.get(precio_key, 45000)
            costo = precio_placa * info['cantidad_placas']
            costo_total += costo
        
        # Aplicar margen
        costo_con_margen = int(costo_total * self.PRECIOS['margen_materiales'])
        
        return costo_con_margen
    
    def _estimar_dias_trabajo(self, ancho, alto, cant_puertas):
        """Estima días de trabajo según complejidad"""
        
        # Área del mueble en m²
        area = (ancho * alto) / 10000
        
        # Base: 1 día por cada 3m² + 0.5 días por puerta adicional
        dias = area / 3.0
        if cant_puertas > 2:
            dias += (cant_puertas - 2) * 0.5
        
        # Mínimo 1 día, máximo 4 días para un placard
        dias = max(1.0, min(4.0, dias))
        
        return round(dias, 1)
    
    def formatear_precio_ars(self, precio):
        """Formatea precio en pesos argentinos"""
        return f"${precio:,.0f}".replace(",", ".")
    
    def obtener_precio_formateado(self):
        """Retorna precio total formateado en ARS"""
        if not self.desglose:
            return "Precio no calculado"
        
        return self.formatear_precio_ars(self.desglose['total'])
    
    def obtener_resumen_simple(self):
        """Retorna resumen simple para mostrar al cliente"""
        if not self.desglose:
            return "No hay cálculo disponible"
        
        return f"""
PRESUPUESTO FINAL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💰 PRECIO TOTAL: {self.formatear_precio_ars(self.desglose['total'])} ARS

Incluye:
  ✓ Materiales y herrajes
  ✓ Mano de obra ({self.desglose['dias_trabajo']} días)
  ✓ Flete ida y vuelta
  
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


# Test
if __name__ == "__main__":
    calc = CalculadoraPreciosCompleta()
    
    resultado = calc.calcular_precio_placard(
        ancho_cm=300,
        alto_cm=250,
        prof_cm=60,
        color="blanco",
        cant_puertas=2,
        barras_colgar=1
    )
    
    print("\n" + "="*50)
    print("CALCULADORA DE PRECIOS - TEST")
    print("="*50)
    print(f"\nPrecio Total: {calc.formatear_precio_ars(resultado['precio_total'])}")
    print("\nDesglose:")
    for key, valor in resultado['desglose'].items():
        if key != 'dias_trabajo':
            if isinstance(valor, (int, float)):
                print(f"  {key}: {calc.formatear_precio_ars(valor)}")
            else:
                print(f"  {key}: {valor}")
    print("\n" + calc.obtener_resumen_simple())
