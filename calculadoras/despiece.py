from typing import List, Dict

class CalculadorDespiece:
    ALTO_PLACA = 275
    ANCHO_PLACA = 183
    
    def __init__(self):
        self.cortes = []
        self.placas_necesarias = {}
    
    def agregar_corte(self, nombre, material, color, alto, ancho, cantidad):
        for i in range(cantidad):
            self.cortes.append({
                'nombre': f"{nombre}_{i+1}",
                'material': material,
                'color': color,
                'alto': alto,
                'ancho': ancho
            })
    
    def calcular_placas(self):
        grupos = {}
        for corte in self.cortes:
            key = f"{corte['material']}_{corte['color']}"
            if key not in grupos:
                grupos[key] = []
            grupos[key].append(corte)
        
        resultado = {}
        for key, cortes_grupo in grupos.items():
            area_total = sum(c['alto'] * c['ancho'] for c in cortes_grupo)
            area_placa = self.ALTO_PLACA * self.ANCHO_PLACA
            placas = int((area_total * 1.15) / area_placa) + 1
            
            material, color = key.split('_', 1)
            resultado[key] = {
                'material': material,
                'color': color,
                'cantidad_placas': placas,
                'cantidad_cortes': len(cortes_grupo)
            }
        
        self.placas_necesarias = resultado
        return resultado
    
    def obtener_resumen(self):
        placas = self.calcular_placas()
        return {
            'total_cortes': len(self.cortes),
            'placas_necesarias': placas
        }

if __name__ == "__main__":
    calc = CalculadorDespiece()
    
    calc.agregar_corte("lateral", "melamina18", "blanco", 200, 60, 2)
    calc.agregar_corte("techo", "melamina18", "blanco", 238, 60, 1)
    calc.agregar_corte("piso", "melamina18", "blanco", 238, 60, 1)
    
    resumen = calc.obtener_resumen()
    
    print("\nRESUMEN DESPIECE:")
    print(f"Total cortes: {resumen['total_cortes']}")
    print("\nPlacas necesarias:")
    for key, info in resumen['placas_necesarias'].items():
        print(f"  {info['material']} {info['color']}: {info['cantidad_placas']} placas")
