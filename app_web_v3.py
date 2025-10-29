from flask import Flask, render_template_string, request, jsonify, send_from_directory
from agentes.agente_consultor import AgenteConsultor
from agentes.agente_disenador import AgenteDisenador
import sys
import os
import re
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importar generadores V3
from generador_planos_v3 import GeneradorPlanosV3, calcular_distribucion_interna
from generador_renders_v3 import GeneradorRendersV3
from calculadora_precios import CalculadoraPreciosCompleta

app = Flask(__name__)
os.makedirs('static', exist_ok=True)

# HTML MEJORADO
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Carpintero AI - Presupuestos Profesionales</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            max-width: 1000px;
            width: 100%;
            padding: 40px;
            animation: fadeIn 0.5s ease-in;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .header {
            text-align: center;
            margin-bottom: 40px;
        }
        
        .logo {
            font-size: 48px;
            margin-bottom: 10px;
        }
        
        h1 {
            color: #2d3748;
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 10px;
        }
        
        .subtitle {
            color: #718096;
            font-size: 16px;
        }
        
        .version-badge {
            display: inline-block;
            background: linear-gradient(135deg, #48bb78, #38a169);
            color: white;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 11px;
            font-weight: 600;
            margin-left: 10px;
            letter-spacing: 0.5px;
        }
        
        .input-section {
            margin-bottom: 30px;
        }
        
        label {
            display: block;
            color: #4a5568;
            font-weight: 600;
            margin-bottom: 10px;
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        textarea {
            width: 100%;
            min-height: 120px;
            padding: 16px;
            border: 2px solid #e2e8f0;
            border-radius: 12px;
            font-size: 16px;
            font-family: inherit;
            resize: vertical;
            transition: all 0.3s ease;
        }
        
        textarea:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        .btn-primary {
            width: 100%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 18px 32px;
            font-size: 18px;
            font-weight: 600;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.3s ease;
            text-transform: uppercase;
            letter-spacing: 1px;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 25px rgba(102, 126, 234, 0.4);
        }
        
        .btn-primary:active {
            transform: translateY(0);
        }
        
        .btn-primary:disabled {
            background: #cbd5e0;
            cursor: not-allowed;
            transform: none;
        }
        
        .loading {
            display: none;
            text-align: center;
            padding: 40px;
        }
        
        .loading-spinner {
            border: 4px solid #e2e8f0;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .loading-text {
            color: #4a5568;
            font-size: 16px;
            font-weight: 500;
            margin-bottom: 10px;
        }
        
        .loading-detail {
            color: #718096;
            font-size: 14px;
        }
        
        .results {
            display: none;
            margin-top: 40px;
            padding-top: 40px;
            border-top: 2px solid #e2e8f0;
        }
        
        .results-title {
            text-align: center;
            color: #2d3748;
            font-size: 24px;
            font-weight: 700;
            margin-bottom: 30px;
        }
        
        .price-banner {
            background: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
            color: white;
            padding: 30px;
            border-radius: 12px;
            text-align: center;
            margin-bottom: 30px;
            box-shadow: 0 10px 25px rgba(72, 187, 120, 0.3);
        }
        
        .price-label {
            font-size: 14px;
            text-transform: uppercase;
            letter-spacing: 1px;
            opacity: 0.9;
            margin-bottom: 10px;
        }
        
        .price-amount {
            font-size: 48px;
            font-weight: 700;
            margin-bottom: 10px;
        }
        
        .price-details {
            font-size: 14px;
            opacity: 0.9;
        }
        
        .images-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .image-card {
            background: #f7fafc;
            border-radius: 12px;
            padding: 20px;
            text-align: center;
            transition: transform 0.3s ease;
        }
        
        .image-card:hover {
            transform: translateY(-5px);
        }
        
        .image-card h3 {
            color: #2d3748;
            font-size: 16px;
            font-weight: 600;
            margin-bottom: 15px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .image-card img {
            width: 100%;
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
            cursor: pointer;
        }
        
        .image-card img:hover {
            transform: scale(1.02);
        }
        
        .feature-badge {
            display: inline-block;
            background: #e6fffa;
            color: #234e52;
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 11px;
            font-weight: 600;
            margin-top: 8px;
        }
        
        .btn-new {
            width: 100%;
            background: #4a5568;
            color: white;
            border: none;
            padding: 16px;
            font-size: 16px;
            font-weight: 600;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .btn-new:hover {
            background: #2d3748;
            transform: translateY(-2px);
        }
        
        .error {
            display: none;
            background: #fed7d7;
            border: 2px solid #fc8181;
            color: #c53030;
            padding: 20px;
            border-radius: 12px;
            margin-top: 20px;
            text-align: center;
        }
        
        @media (max-width: 768px) {
            .container {
                padding: 24px;
            }
            
            h1 {
                font-size: 24px;
            }
            
            .price-amount {
                font-size: 36px;
            }
            
            .images-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="logo">🪚🤖</div>
            <h1>CARPINTERO AI <span class="version-badge">V3.0 PRO</span></h1>
            <p class="subtitle">Planos técnicos + Renders sincronizados</p>
        </div>
        
        <div id="form-section">
            <div class="input-section">
                <label for="consulta">Descripción del mueble</label>
                <textarea 
                    id="consulta" 
                    placeholder="Ejemplo: Necesito un placard blanco de 3 metros de ancho por 2.5 metros de alto con 2 puertas corredizas"
                ></textarea>
            </div>
            
            <button class="btn-primary" onclick="generarPresupuesto()">
                ✨ Generar Presupuesto Profesional
            </button>
        </div>
        
        <div class="loading" id="loading">
            <div class="loading-spinner"></div>
            <div class="loading-text">Generando tu presupuesto profesional...</div>
            <div class="loading-detail">
                ⚙️ Calculando distribución interna<br>
                📐 Creando plano técnico detallado<br>
                🎨 Generando render 3D sincronizado<br>
                💰 Calculando precio preciso
            </div>
            <div class="loading-detail" style="margin-top: 15px; font-weight: 600;">
                Tiempo estimado: 60-90 segundos
            </div>
        </div>
        
        <div class="error" id="error">
            ❌ <span id="error-message"></span>
        </div>
        
        <div class="results" id="results">
            <h2 class="results-title">📋 Tu Presupuesto Profesional</h2>
            
            <div class="price-banner">
                <div class="price-label">Precio Total</div>
                <div class="price-amount" id="precio-total">$0</div>
                <div class="price-details" id="precio-detalles">Incluye materiales, herrajes, mano de obra y flete</div>
            </div>
            
            <div class="images-grid">
                <div class="image-card">
                    <h3>📐 Plano Técnico</h3>
                    <img id="plano-img" src="" alt="Plano Técnico" onclick="window.open(this.src)">
                    <div class="feature-badge">4 vistas con distribución interna</div>
                </div>
                <div class="image-card">
                    <h3>🏠 Render 3D</h3>
                    <img id="render-img" src="" alt="Render 3D" onclick="window.open(this.src)">
                    <div class="feature-badge">Sincronizado con plano</div>
                </div>
            </div>
            
            <button class="btn-new" onclick="location.reload()">
                🔄 Hacer Nuevo Presupuesto
            </button>
        </div>
    </div>
    
    <script>
        async function generarPresupuesto() {
            const consulta = document.getElementById('consulta').value.trim();
            
            if (!consulta) {
                mostrarError('Por favor ingresa la descripción del mueble');
                return;
            }
            
            document.getElementById('form-section').style.display = 'none';
            document.getElementById('loading').style.display = 'block';
            document.getElementById('error').style.display = 'none';
            document.getElementById('results').style.display = 'none';
            
            try {
                const response = await fetch('/generar', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ consulta: consulta })
                });
                
                if (!response.ok) {
                    throw new Error('Error en el servidor');
                }
                
                const data = await response.json();
                
                if (data.error) {
                    throw new Error(data.error);
                }
                
                mostrarResultados(data);
                
            } catch (error) {
                mostrarError(error.message);
                document.getElementById('form-section').style.display = 'block';
            }
            
            document.getElementById('loading').style.display = 'none';
        }
        
        function mostrarResultados(data) {
            document.getElementById('precio-total').textContent = data.precio;
            document.getElementById('precio-detalles').textContent = data.detalles;
            document.getElementById('plano-img').src = '/static/' + data.plano;
            document.getElementById('render-img').src = '/static/' + data.render;
            document.getElementById('results').style.display = 'block';
        }
        
        function mostrarError(mensaje) {
            document.getElementById('error-message').textContent = mensaje;
            document.getElementById('error').style.display = 'block';
        }
        
        document.getElementById('consulta').addEventListener('keydown', function(e) {
            if (e.ctrlKey && e.key === 'Enter') {
                generarPresupuesto();
            }
        });
    </script>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/generar', methods=['POST'])
def generar():
    """Endpoint principal - genera presupuesto con plano y render sincronizados"""
    try:
        consulta = request.json['consulta']
        print(f"\n{'='*70}")
        print(f"NUEVA CONSULTA V3: {consulta}")
        print(f"{'='*70}\n")
        
        # 1. EXTRAER DIMENSIONES
        print("[1/5] Analizando consulta...")
        dimensiones = extraer_dimensiones(consulta, consulta)
        print(f"✓ Dimensiones: {dimensiones['ancho']}×{dimensiones['alto']}×{dimensiones['prof']}cm")
        print(f"✓ Color: {dimensiones['color']}, Puertas: {dimensiones['puertas']}\n")
        
        # 2. CALCULAR DISTRIBUCIÓN INTERNA (la misma para plano y render)
        print("[2/5] Calculando distribución interna óptima...")
        distribucion = calcular_distribucion_interna(
            dimensiones['ancho'], 
            dimensiones['alto']
        )
        print(f"✓ Secciones: {distribucion['divisiones_verticales'] + 1}")
        print(f"✓ Barras para colgar: {len(distribucion['barras_colgar'])}")
        print(f"✓ Cajones: {len(distribucion['cajones'])}\n")
        
        # 3. GENERAR PLANO TÉCNICO V3
        print("[3/5] Generando plano técnico profesional...")
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        plano_filename = f"plano_v3_{timestamp}.png"
        plano_path = os.path.join('static', plano_filename)
        
        gen_planos = GeneradorPlanosV3()
        gen_planos.generar_plano_placard(
            ancho_cm=dimensiones['ancho'],
            alto_cm=dimensiones['alto'],
            prof_cm=dimensiones['prof'],
            cant_puertas=dimensiones['puertas'],
            color=dimensiones['color'],
            distribucion_interna=distribucion,
            filepath=plano_path
        )
        print(f"✅ Plano generado: {plano_filename}\n")
        
        # 4. GENERAR RENDER 3D V3 (sincronizado con el plano)
        print("[4/5] Generando render 3D sincronizado...")
        render_filename = f"render_v3_{timestamp}.png"
        render_path = os.path.join('static', render_filename)
        
        gen_renders = GeneradorRendersV3()
        gen_renders.generar_render_placard(
            ancho_cm=dimensiones['ancho'],
            alto_cm=dimensiones['alto'],
            prof_cm=dimensiones['prof'],
            color=dimensiones['color'],
            cant_puertas=dimensiones['puertas'],
            distribucion_interna=distribucion,  # MISMA distribución que el plano
            filepath=render_path
        )
        print(f"✅ Render generado: {render_filename}\n")
        
        # 5. CALCULAR PRECIO
        print("[5/5] Calculando precio...")
        calc = CalculadoraPreciosCompleta()
        resultado_precio = calc.calcular_precio_placard(
            ancho_cm=dimensiones['ancho'],
            alto_cm=dimensiones['alto'],
            prof_cm=dimensiones['prof'],
            color=dimensiones['color'],
            cant_puertas=dimensiones['puertas'],
            barras_colgar=len(distribucion['barras_colgar'])
        )
        
        precio_formateado = calc.formatear_precio_ars(resultado_precio['precio_total'])
        dias = resultado_precio['desglose']['dias_trabajo']
        
        print(f"✅ Precio calculado: {precio_formateado}")
        print(f"\n{'='*70}")
        print("✨ PRESUPUESTO V3 COMPLETADO")
        print(f"{'='*70}\n")
        
        return jsonify({
            'precio': precio_formateado,
            'detalles': f'Incluye materiales, herrajes, {dias} días de trabajo y flete',
            'plano': plano_filename,
            'render': render_filename
        })
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Error al generar presupuesto: {str(e)}'}), 500

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

def extraer_dimensiones(consulta, specs):
    """Extrae dimensiones y características del texto"""
    texto = consulta.lower() + " " + specs.lower()
    
    dimensiones = {
        'ancho': 200,
        'alto': 200,
        'prof': 60,
        'puertas': 2,
        'color': 'blanco'
    }
    
    # Ancho
    ancho_match = re.search(r'(\d+(?:\.\d+)?)\s*m(?:etros?)?\s*(?:de)?\s*ancho', texto)
    if ancho_match:
        dimensiones['ancho'] = int(float(ancho_match.group(1)) * 100)
    else:
        ancho_match = re.search(r'(\d+)\s*cm\s*(?:de)?\s*ancho', texto)
        if ancho_match:
            dimensiones['ancho'] = int(ancho_match.group(1))
    
    # Alto
    alto_match = re.search(r'(\d+(?:\.\d+)?)\s*m(?:etros?)?\s*(?:de)?\s*alto', texto)
    if alto_match:
        dimensiones['alto'] = int(float(alto_match.group(1)) * 100)
    else:
        alto_match = re.search(r'(\d+)\s*cm\s*(?:de)?\s*alto', texto)
        if alto_match:
            dimensiones['alto'] = int(alto_match.group(1))
    
    # Profundidad
    prof_match = re.search(r'(\d+)\s*cm\s*(?:de)?\s*prof', texto)
    if prof_match:
        dimensiones['prof'] = int(prof_match.group(1))
    
    # Puertas
    puertas_match = re.search(r'(\d+)\s*puerta', texto)
    if puertas_match:
        dimensiones['puertas'] = int(puertas_match.group(1))
    
    # Color
    colores = ['blanco', 'negro', 'gris', 'roble', 'cerezo', 'cedro']
    for color in colores:
        if color in texto:
            dimensiones['color'] = color
            break
    
    return dimensiones

if __name__ == '__main__':
    print("\n" + "="*70)
    print(" "*18 + "CARPINTERO AI v3.0 PRO")
    print(" "*12 + "Planos y Renders Profesionales Sincronizados")
    print("="*70)
    print("\n🚀 Servidor iniciando en http://localhost:5000")
    print("📝 Presiona Ctrl+C para detener")
    print("\n💡 NOVEDADES V3:")
    print("  ✅ Planos con 4 vistas completas + distribución interna")
    print("  ✅ Renders sincronizados con el plano técnico")
    print("  ✅ Distribución inteligente: cajones, estantes, barras")
    print("  ✅ Diseño profesional listo para clientes\n")
    
    app.run(debug=True, port=5000, host='0.0.0.0')
