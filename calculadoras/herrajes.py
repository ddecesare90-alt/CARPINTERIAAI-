class CalculadorHerrajes:
    CATALOGO = {
        'riel_placard_2p': {'precio': 15000, 'descripcion': 'Riel para 2 puertas'},
        'riel_placard_3p': {'precio': 22000, 'descripcion': 'Riel para 3 puertas'},
        'rueda_placard': {'precio': 1200, 'descripcion': 'Rueda para puerta'},
        'freno_placard': {'precio': 1500, 'descripcion': 'Freno para puerta'},
        'manija_moderna': {'precio': 1500, 'descripcion': 'Manija moderna'},
        'barra_colgar': {'precio': 3500, 'descripcion': 'Barra para colgar'},
        'flange': {'precio': 800, 'descripcion': 'Flange para barra'}
    }
    
    def __init__(self):
        self.herrajes = []
    
    def calcular_para_placard(self, cant_puertas, barras_colgar=0):
        herrajes = []
        
        if cant_puertas == 2:
            herrajes.append({'tipo': 'riel_placard_2p', 'cantidad': 1})
        elif cant_puertas == 3:
            herrajes.append({'tipo': 'riel_placard_3p', 'cantidad': 1})
        
        herrajes.append({'tipo': 'rueda_placard', 'cantidad': cant_puertas * 2})
        herrajes.append({'tipo': 'freno_placard', 'cantidad': cant_puertas})
        herrajes.append({'tipo': 'manija_moderna', 'cantidad': cant_puertas})
        
        if barras_colgar > 0:
            herrajes.append({'tipo': 'barra_colgar', 'cantidad': barras_colgar})
            herrajes.append({'tipo': 'flange', 'cantidad': barras_colgar * 2})
        
        self.herrajes = herrajes
        return herrajes
    
    def calcular_costo(self):
        total = 0
        for h in self.herrajes:
            precio = self.CATALOGO[h['tipo']]['precio']
            total += precio * h['cantidad']
        return total
    
    def generar_listado(self):
        listado = "HERRAJES NECESARIOS:\n\n"
        for h in self.herrajes:
            info = self.CATALOGO[h['tipo']]
            subtotal = info['precio'] * h['cantidad']
            listado += f"{info['descripcion']}\n"
            listado += f"  Cantidad: {h['cantidad']}\n"
            listado += f"  Precio unit: ${info['precio']:,}\n"
            listado += f"  Subtotal: ${subtotal:,}\n\n"
        listado += f"TOTAL: ${self.calcular_costo():,}\n"
        return listado

if __name__ == "__main__":
    calc = CalculadorHerrajes()
    calc.calcular_para_placard(cant_puertas=2, barras_colgar=1)
    print(calc.generar_listado())