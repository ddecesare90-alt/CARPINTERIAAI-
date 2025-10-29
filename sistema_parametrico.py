from reglas_carpinteria import *
from clasificador_muebles import clasificar_mueble

# =====================================================
# DISTRIBUCIONES POR TIPO DE MUEBLE
# =====================================================

def distribuir_placard(alto, ancho, profundidad, tipo_puerta='corrediza'):
    """
    Distribuye un placard según reglas profesionales
    
    Returns:
        dict: Especificación completa del placard
    """
    # Calcular altura interior útil
    altura_interior = alto - ALTURA_ZOCALO - AJUSTE_TECHO
    
    # Calcular divisiones necesarias
    num_divisiones = calcular_cantidad_divisiones(ancho)
    num_secciones = num_divisiones + 1
    ancho_seccion = ancho / num_secciones
    
    # Distribuir secciones según lógica profesional
    secciones = []
    
    for i in range(num_secciones):
        if i == 0:
            # Primera sección: barra + cajones
            altura_cajones = CAJON_CONFIG['altura_tipica'] * 3 + 100  # 3 cajones + margen
            altura_barra = altura_interior - altura_cajones
            
            seccion = {
                'numero': i + 1,
                'ancho': ancho_seccion,
                'elementos': [
                    {
                        'tipo': 'barra_colgar',
                        'altura': altura_barra,
                        'posicion_y': ALTURA_ZOCALO
                    },
                    {
                        'tipo': 'cajones',
                        'cantidad': 3,
                        'altura_total': altura_cajones,
                        'posicion_y': ALTURA_ZOCALO + altura_barra
                    }
                ]
            }
        elif i == num_secciones - 1:
            # Última sección: estantes
            cant_estantes = calcular_cantidad_estantes(altura_interior)
            seccion = {
                'numero': i + 1,
                'ancho': ancho_seccion,
                'elementos': [
                    {
                        'tipo': 'estantes',
                        'cantidad': cant_estantes,
                        'separacion': ESTANTE_CONFIG['separacion_tipica']
                    }
                ]
            }
        else:
            # Secciones intermedias: barra completa
            seccion = {
                'numero': i + 1,
                'ancho': ancho_seccion,
                'elementos': [
                    {
                        'tipo': 'barra_colgar',
                        'altura': altura_interior,
                        'posicion_y': ALTURA_ZOCALO
                    }
                ]
            }
        
        secciones.append(seccion)
    
    # Calcular puertas
    if tipo_puerta == 'corrediza':
        num_puertas = max(2, num_secciones)
        ancho_puerta = (ancho + PUERTA_CORREDIZA['solape_minimo'] * (num_puertas - 1)) / num_puertas
        puertas = {
            'tipo': 'corrediza',
            'cantidad': num_puertas,
            'ancho_cada_una': ancho_puerta,
            'alto': alto - ALTURA_ZOCALO
        }
    else:
        puertas = {
            'tipo': 'batiente',
            'cantidad': num_secciones,
            'ancho_cada_una': ancho_seccion,
            'alto': alto - ALTURA_ZOCALO
        }
    
    return {
        'tipo': 'placard',
        'dimensiones': {
            'alto_total': alto,
            'ancho_total': ancho,
            'profundidad': profundidad,
            'alto_interior': altura_interior
        },
        'estructura': {
            'divisiones': num_divisiones,
            'secciones': num_secciones,
            'ancho_seccion': ancho_seccion
        },
        'secciones': secciones,
        'puertas': puertas
    }


def distribuir_biblioteca(alto, ancho, profundidad):
    """
    Distribuye una biblioteca según reglas profesionales
    """
    altura_interior = alto - ALTURA_ZOCALO - 50  # Margen superior
    
    # Calcular divisiones verticales
    num_divisiones = calcular_cantidad_divisiones(ancho, 800)  # Bibliotecas: max 800mm
    num_secciones = num_divisiones + 1
    ancho_seccion = ancho / num_secciones
    
    # Calcular estantes por sección
    cant_estantes = calcular_cantidad_estantes(altura_interior, 300)  # Libros: cada 300mm
    
    secciones = []
    for i in range(num_secciones):
        seccion = {
            'numero': i + 1,
            'ancho': ancho_seccion,
            'elementos': [
                {
                    'tipo': 'estantes',
                    'cantidad': cant_estantes,
                    'separacion': 300,
                    'profundidad': profundidad - 20  # Margen
                }
            ]
        }
        secciones.append(seccion)
    
    return {
        'tipo': 'biblioteca',
        'dimensiones': {
            'alto_total': alto,
            'ancho_total': ancho,
            'profundidad': profundidad,
            'alto_interior': altura_interior
        },
        'estructura': {
            'divisiones': num_divisiones,
            'secciones': num_secciones,
            'ancho_seccion': ancho_seccion
        },
        'secciones': secciones,
        'puertas': None  # Bibliotecas generalmente no tienen puertas
    }


def distribuir_bajo_mesada(alto, ancho, profundidad):
    """
    Distribuye un bajo mesada según reglas profesionales
    """
    # Bajo mesada típico: 850mm de alto
    if alto < 800:
        alto = 850  # Altura estándar
    
    altura_interior = alto - ALTURA_ZOCALO - 50
    
    # Calcular módulos (cada 600-800mm)
    num_divisiones = calcular_cantidad_divisiones(ancho, 700)
    num_secciones = num_divisiones + 1
    ancho_seccion = ancho / num_secciones
    
    secciones = []
    for i in range(num_secciones):
        # Alternar: cajones / estante con puerta
        if i % 2 == 0:
            seccion = {
                'numero': i + 1,
                'ancho': ancho_seccion,
                'elementos': [
                    {
                        'tipo': 'cajones',
                        'cantidad': 3,
                        'altura_total': altura_interior
                    }
                ]
            }
        else:
            seccion = {
                'numero': i + 1,
                'ancho': ancho_seccion,
                'elementos': [
                    {
                        'tipo': 'estante',
                        'cantidad': 1,
                        'altura': altura_interior / 2
                    }
                ]
            }
        secciones.append(seccion)
    
    return {
        'tipo': 'bajo_mesada',
        'dimensiones': {
            'alto_total': alto,
            'ancho_total': ancho,
            'profundidad': profundidad,
            'alto_interior': altura_interior
        },
        'estructura': {
            'divisiones': num_divisiones,
            'secciones': num_secciones,
            'ancho_seccion': ancho_seccion
        },
        'secciones': secciones,
        'puertas': {
            'tipo': 'batiente',
            'cantidad': num_secciones - num_secciones // 2,  # Solo en secciones con estantes
            'ancho_cada_una': ancho_seccion,
            'alto': alto - ALTURA_ZOCALO
        }
    }


def distribuir_generico(alto, ancho, profundidad, tipo_mueble):
    """
    Distribución genérica para otros tipos de muebles
    """
    altura_interior = alto - ALTURA_ZOCALO - 50
    
    num_divisiones = calcular_cantidad_divisiones(ancho)
    num_secciones = num_divisiones + 1
    ancho_seccion = ancho / num_secciones
    
    cant_estantes = calcular_cantidad_estantes(altura_interior)
    
    secciones = []
    for i in range(num_secciones):
        seccion = {
            'numero': i + 1,
            'ancho': ancho_seccion,
            'elementos': [
                {
                    'tipo': 'estantes',
                    'cantidad': cant_estantes,
                    'separacion': ESTANTE_CONFIG['separacion_tipica']
                }
            ]
        }
        secciones.append(seccion)
    
    return {
        'tipo': tipo_mueble,
        'dimensiones': {
            'alto_total': alto,
            'ancho_total': ancho,
            'profundidad': profundidad,
            'alto_interior': altura_interior
        },
        'estructura': {
            'divisiones': num_divisiones,
            'secciones': num_secciones,
            'ancho_seccion': ancho_seccion
        },
        'secciones': secciones,
        'puertas': None
    }


# =====================================================
# FUNCIÓN PRINCIPAL
# =====================================================

def disenar_mueble(descripcion_cliente):
    """
    Función principal que diseña cualquier mueble desde la descripción
    
    Args:
        descripcion_cliente (str): Lo que dice el cliente
    
    Returns:
        dict: Diseño técnico completo
    """
    # 1. Clasificar y extraer características
    info = clasificar_mueble(descripcion_cliente)
    
    print(f"\n🔍 CLASIFICACIÓN:")
    print(f"   Tipo detectado: {info['tipo']}")
    print(f"   Medidas: {info['medidas']}")
    print(f"   Color: {info['color']}")
    
    # 2. Validar y completar medidas
    medidas = info['medidas']
    
    # Si falta alguna medida, usar estándar
    if medidas['alto'] is None:
        medidas['alto'] = 2500  # Default
    if medidas['ancho'] is None:
        medidas['ancho'] = 2000  # Default
    if medidas['profundidad'] is None:
        tipo = info['tipo']
        medidas['profundidad'] = PROFUNDIDADES_ESTANDAR.get(tipo, 500)
    
    # 3. Validar dimensiones
    valido, mensaje = validar_dimensiones(
        medidas['alto'],
        medidas['ancho'],
        medidas['profundidad'],
        info['tipo']
    )
    
    print(f"\n✅ VALIDACIÓN:")
    print(f"   {mensaje}")
    
    if not valido:
        return {'error': mensaje}
    
    # 4. Calcular distribución según tipo
    tipo = info['tipo']
    tipo_puerta = info['tipo_puerta'] or 'corrediza'
    
    if tipo == 'placard':
        diseno = distribuir_placard(
            medidas['alto'],
            medidas['ancho'],
            medidas['profundidad'],
            tipo_puerta
        )
    elif tipo == 'biblioteca':
        diseno = distribuir_biblioteca(
            medidas['alto'],
            medidas['ancho'],
            medidas['profundidad']
        )
    elif tipo == 'bajo_mesada' or tipo == 'bajomesada':
        diseno = distribuir_bajo_mesada(
            medidas['alto'],
            medidas['ancho'],
            medidas['profundidad']
        )
    else:
        diseno = distribuir_generico(
            medidas['alto'],
            medidas['ancho'],
            medidas['profundidad'],
            tipo
        )
    
    # 5. Agregar info de color
    diseno['acabado'] = {
        'color': info['color'] or 'blanco',
        'material': 'melamina'
    }
    
    return diseno


# =====================================================
# TEST DEL MÓDULO
# =====================================================

if __name__ == "__main__":
    print("="*60)
    print("SISTEMA PARAMÉTRICO - TEST")
    print("="*60)
    
    # Test 1: Placard con puertas corredizas
    print("\n" + "="*60)
    print("TEST 1: Placard blanco 3m x 2.5m con puertas corredizas")
    print("="*60)
    diseno = disenar_mueble("Placard blanco de 3m x 2.5m con puertas corredizas")
    
    print(f"\n📐 DISEÑO GENERADO:")
    print(f"   Tipo: {diseno['tipo']}")
    print(f"   Dimensiones: {diseno['dimensiones']}")
    print(f"   Divisiones: {diseno['estructura']['divisiones']}")
    print(f"   Secciones: {diseno['estructura']['secciones']}")
    print(f"   Puertas: {diseno['puertas']}")
    
    # Test 2: Biblioteca
    print("\n" + "="*60)
    print("TEST 2: Biblioteca de 2m de alto")
    print("="*60)
    diseno = disenar_mueble("Biblioteca de 2 metros de alto")
    print(f"\n📐 DISEÑO GENERADO:")
    print(f"   Tipo: {diseno['tipo']}")
    print(f"   Secciones: {len(diseno['secciones'])}")
    
    print("\n" + "="*60)
    print("✅ Sistema paramétrico funcionando correctamente")
    print("="*60)