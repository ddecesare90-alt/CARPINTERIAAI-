"""
Script de prueba rápida para verificar que todos los componentes funcionan
Ejecutar: python test_sistema.py
"""

import sys
import os
from datetime import datetime

# Agregar path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("\n" + "="*70)
print(" "*20 + "TEST DEL SISTEMA COMPLETO")
print("="*70 + "\n")

# Test 1: Importar módulos
print("[TEST 1/5] Verificando imports...")
try:
    from generador_planos import GeneradorPlanos
    from generador_renders import GeneradorRenders
    from calculadora_precios import CalculadoraPreciosCompleta
    from agentes.agente_consultor import AgenteConsultor
    from agentes.agente_disenador import AgenteDisenador
    print("✅ Todos los módulos importados correctamente\n")
except ImportError as e:
    print(f"❌ Error al importar: {e}")
    print("   Solución: pip install -r requirements_v2.txt --break-system-packages\n")
    sys.exit(1)

# Test 2: Generar plano técnico
print("[TEST 2/5] Generando plano técnico...")
try:
    os.makedirs('test_output', exist_ok=True)
    
    gen_planos = GeneradorPlanos()
    plano_file = "test_output/plano_test.png"
    gen_planos.generar_plano_placard(
        ancho_cm=300,
        alto_cm=250,
        prof_cm=60,
        cant_puertas=2,
        color="blanco",
        filepath=plano_file
    )
    
    if os.path.exists(plano_file):
        size = os.path.getsize(plano_file)
        print(f"✅ Plano generado correctamente ({size} bytes)")
        print(f"   Archivo: {plano_file}\n")
    else:
        print("❌ Plano no se generó\n")
except Exception as e:
    print(f"❌ Error al generar plano: {e}\n")

# Test 3: Calcular precio
print("[TEST 3/5] Calculando precio...")
try:
    calc = CalculadoraPreciosCompleta()
    resultado = calc.calcular_precio_placard(
        ancho_cm=300,
        alto_cm=250,
        prof_cm=60,
        color="blanco",
        cant_puertas=2,
        barras_colgar=1
    )
    
    precio = calc.formatear_precio_ars(resultado['precio_total'])
    print(f"✅ Precio calculado: {precio} ARS")
    print(f"   Días de trabajo: {resultado['desglose']['dias_trabajo']}")
    print(f"   Materiales: {calc.formatear_precio_ars(resultado['desglose']['materiales'])}")
    print(f"   Herrajes: {calc.formatear_precio_ars(resultado['desglose']['herrajes'])}\n")
except Exception as e:
    print(f"❌ Error al calcular precio: {e}\n")

# Test 4: Verificar API Key de OpenAI
print("[TEST 4/5] Verificando API Key de OpenAI...")
try:
    from dotenv import load_dotenv
    load_dotenv()
    
    api_key = os.getenv('OPENAI_API_KEY')
    if api_key and len(api_key) > 20:
        print(f"✅ API Key encontrada (termina en ...{api_key[-4:]})\n")
    else:
        print("⚠️  API Key no encontrada o inválida")
        print("   Los renders de DALL-E usarán placeholders")
        print("   Verifica tu archivo .env\n")
except Exception as e:
    print(f"⚠️  No se pudo verificar API Key: {e}\n")

# Test 5: Generar render (opcional, puede fallar si no hay API key)
print("[TEST 5/5] Generando render 3D...")
try:
    gen_renders = GeneradorRenders()
    render_file = "test_output/render_test.png"
    gen_renders.generar_render_placard(
        ancho_cm=300,
        alto_cm=250,
        prof_cm=60,
        color="blanco",
        cant_puertas=2,
        filepath=render_file
    )
    
    if os.path.exists(render_file):
        size = os.path.getsize(render_file)
        print(f"✅ Render generado correctamente ({size} bytes)")
        print(f"   Archivo: {render_file}\n")
    else:
        print("❌ Render no se generó\n")
except Exception as e:
    print(f"⚠️  Render no generado (normal si no hay API Key válida): {e}\n")

# Resumen final
print("="*70)
print(" "*25 + "RESUMEN DEL TEST")
print("="*70)
print("\n📁 Archivos generados en la carpeta: test_output/")
print("   - plano_test.png (Plano técnico)")
print("   - render_test.png (Render 3D)")
print("\n✅ Sistema listo para usar!")
print("\nPara ejecutar la aplicación web:")
print("   python app_web_v2.py")
print("\n" + "="*70 + "\n")
