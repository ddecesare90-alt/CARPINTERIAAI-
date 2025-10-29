from agentes.agente_consultor import AgenteConsultor
from agentes.agente_disenador import AgenteDisenador
from calculadoras.despiece import CalculadorDespiece
from calculadoras.herrajes import CalculadorHerrajes

def sistema_completo(consulta_cliente):
    print("\n" + "="*70)
    print(" "*20 + "CARPINTERO AI - SISTEMA COMPLETO")
    print("="*70)
    
    # 1. Consultar
    print("\n[1/4] Consultando cliente...")
    consultor = AgenteConsultor()
    specs = consultor.consultar_cliente(consulta_cliente)
    print("OK")
    
    # 2. Disenar
    print("\n[2/4] Disenando mueble...")
    disenador = AgenteDisenador()
    diseno = disenador.disenar_mueble(specs)
    print("OK")
    
    # 3. Calcular despiece
    print("\n[3/4] Calculando materiales...")
    calc_desp = CalculadorDespiece()
    calc_desp.agregar_corte("lateral", "melamina18", "blanco", 200, 60, 2)
    calc_desp.agregar_corte("techo", "melamina18", "blanco", 238, 60, 1)
    calc_desp.agregar_corte("piso", "melamina18", "blanco", 238, 60, 1)
    despiece = calc_desp.obtener_resumen()
    print("OK")
    
    # 4. Calcular herrajes
    print("\n[4/4] Calculando herrajes...")
    calc_herr = CalculadorHerrajes()
    calc_herr.calcular_para_placard(cant_puertas=2, barras_colgar=1)
    costo_herrajes = calc_herr.calcular_costo()
    print("OK")
    
    # RESULTADO
    print("\n" + "="*70)
    print("PRESUPUESTO COMPLETO")
    print("="*70)
    print("\n" + str(diseno))
    print("\n" + "-"*70)
    print("\nMATERIALES:")
    for key, info in despiece['placas_necesarias'].items():
        print(f"  {info['material']} {info['color']}: {info['cantidad_placas']} placas")
    print("\n" + calc_herr.generar_listado())
    print("\nFletes: $200,000")
    print("Mano de obra: $400,000/dia")
    print("\n" + "="*70)

if __name__ == "__main__":
    sistema_completo("Necesito un placard blanco de 2m x 2.40m con 2 puertas")