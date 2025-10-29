import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agentes.agente_consultor import AgenteConsultor
from agentes.agente_disenador import AgenteDisenador

def proceso_completo(consulta_cliente):
    print("\n" + "="*70)
    print(" "*20 + "CARPINTERO AI v0.1")
    print("="*70)
    
    print("\n[1/2] Consultando al cliente...")
    consultor = AgenteConsultor()
    especificaciones = consultor.consultar_cliente(consulta_cliente)
    print("Consulta completada")
    
    print("\n[2/2] Disenando mueble...")
    disenador = AgenteDisenador()
    diseno = disenador.disenar_mueble(especificaciones)
    print("Diseno completado")
    
    print("\n" + "="*70)
    print(" "*25 + "RESULTADO FINAL")
    print("="*70)
    print("\nESPECIFICACIONES:")
    print(especificaciones)
    print("\n" + "-"*70)
    print("\nDISENO:")
    print(diseno)
    print("\n" + "="*70)
    
    return {'especificaciones': especificaciones, 'diseno': diseno}

if __name__ == "__main__":
    resultado = proceso_completo(
        "Necesito un placard blanco de 2m x 2.40m con puertas corredizas"
    )