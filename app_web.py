from flask import Flask, render_template, request, jsonify
from agentes.agente_consultor import AgenteConsultor
from agentes.agente_disenador import AgenteDisenador
from calculadoras.despiece import CalculadorDespiece
from calculadoras.herrajes import CalculadorHerrajes

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>CarpinteroAI</title>
        <style>
            body {
                font-family: Arial;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: #f5f5f5;
            }
            h1 {
                color: #333;
                text-align: center;
            }
            textarea {
                width: 100%;
                height: 100px;
                padding: 10px;
                font-size: 16px;
                border: 2px solid #ddd;
                border-radius: 5px;
            }
            button {
                background: #4CAF50;
                color: white;
                padding: 15px 30px;
                font-size: 18px;
                border: none;
                border-radius: 5px;
                cursor: pointer;
                width: 100%;
                margin-top: 10px;
            }
            button:hover {
                background: #45a049;
            }
            #resultado {
                background: white;
                padding: 20px;
                border-radius: 5px;
                margin-top: 20px;
                white-space: pre-wrap;
            }
            .loading {
                text-align: center;
                color: #666;
                padding: 20px;
            }
        </style>
    </head>
    <body>
        <h1>🪚 CARPINTERO AI 🤖</h1>
        <h3>Generador de Presupuestos Inteligente</h3>
        
        <textarea id="consulta" placeholder="Ejemplo: Necesito un placard blanco de 2m x 2.40m con 2 puertas corredizas"></textarea>
        
        <button onclick="generar()">GENERAR PRESUPUESTO</button>
        
        <div id="resultado"></div>
        
        <script>
            function generar() {
                const consulta = document.getElementById('consulta').value;
                const resultado = document.getElementById('resultado');
                
                if (!consulta) {
                    alert('Por favor ingresa una consulta');
                    return;
                }
                
                resultado.innerHTML = '<div class="loading">⏳ Generando presupuesto... Esto tarda 60-90 segundos...</div>';
                
                fetch('/generar', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({consulta: consulta})
                })
                .then(r => r.json())
                .then(data => {
                    resultado.innerHTML = '<h3>✅ PRESUPUESTO GENERADO:</h3>' + data.resultado;
                })
                .catch(err => {
                    resultado.innerHTML = '<h3>❌ ERROR:</h3>' + err;
                });
            }
        </script>
    </body>
    </html>
    '''

@app.route('/generar', methods=['POST'])
def generar():
    try:
        consulta = request.json['consulta']
        
        # Ejecutar sistema
        consultor = AgenteConsultor()
        specs = consultor.consultar_cliente(consulta)
        
        disenador = AgenteDisenador()
        diseno = disenador.disenar_mueble(specs)
        
        calc_herr = CalculadorHerrajes()
        calc_herr.calcular_para_placard(cant_puertas=2, barras_colgar=1)
        herrajes = calc_herr.generar_listado()
        
        resultado = f"DISEÑO:\n{diseno}\n\n{herrajes}\n\nFletes: $200,000\nMano de obra: $400,000/dia"
        
        return jsonify({'resultado': resultado})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)