

# =====================================================
# MEDIDAS ESTÁNDAR DE MATERIALES
# =====================================================

# Melamina - Medidas de placas disponibles en Argentina
PLACA_MELAMINA = {
    'alto': 2750,  # mm
    'ancho': 1830,  # mm
    'espesores': [15, 18, 25]  # mm - Los más comunes
}

# Medidas de tapacanto
TAPACANTO_ESPESOR = 0.4  # mm (despreciable en cálculos)

# =====================================================
# REGLAS DE CONSTRUCCIÓN
# =====================================================

# Alturas estándar
ALTURA_ZOCALO = 100  # mm - Espacio inferior típico
AJUSTE_TECHO = 50    # mm - Espacio superior para instalación

# Profundidades estándar según tipo de mueble
PROFUNDIDADES_ESTANDAR = {
    'placard': 600,      # mm - Profundidad estándar para colgar ropa
    'biblioteca': 300,   # mm - Para libros
    'alacena': 350,      # mm - Para cocina
    'bajo_mesada': 600,  # mm - Estándar cocina
    'escritorio': 600,   # mm - Profundidad cómoda
    'rack_tv': 400,      # mm - Para equipos
    'zapatero': 300,     # mm - Ancho de zapato promedio
    'bajomesada': 600    # mm - Alias de bajo_mesada
}

# =====================================================
# REGLAS DE BARRAS Y ESTANTES
# =====================================================

# Barras para colgar ropa
BARRA_COLGAR = {
    'altura_minima': 1800,      # mm - Mínimo para colgar ropa larga
    'altura_recomendada': 2000, # mm - Ideal
    'distancia_pared': 100,     # mm - Separación de la pared trasera
    'diametro': 25             # mm - Diámetro típico de barra cromada
}

# Estantes
ESTANTE_CONFIG = {
    'ancho_max_sin_refuerzo': 900,  # mm - Sin vencerse
    'ancho_ideal': 700,              # mm - Óptimo
    'separacion_minima': 300,        # mm - Entre estantes
    'separacion_tipica': 350         # mm - Separación común
}

# =====================================================
# REGLAS DE CAJONES
# =====================================================

CAJON_CONFIG = {
    'altura_minima': 120,      # mm
    'altura_tipica': 150,      # mm
    'altura_maxima': 300,      # mm
    'profundidad_tipica': 450, # mm - Menos que el mueble
    'separacion_entre_cajones': 20  # mm
}

# =====================================================
# REGLAS DE PUERTAS
# =====================================================

PUERTA_BATIENTE = {
    'bisagra_separacion': 150,  # mm desde bordes
    'bisagra_cantidad_min': 2,  # Por puerta liviana
    'bisagra_cantidad_rec': 3,  # Por puerta estándar
    'manija_altura': 1000       # mm desde el suelo
}

PUERTA_CORREDIZA = {
    'cantidad_rieles': 2,           # Superior e inferior
    'guia_superior': True,          # Riel superior
    'guia_inferior': True,          # Riel inferior
    'solape_minimo': 50,            # mm - Solapamiento entre puertas
    'holgura_lateral': 10           # mm - Por lado
}

# =====================================================
# VALIDACIONES Y LÍMITES
# =====================================================

LIMITES_GENERALES = {
    'altura_minima_mueble': 400,    # mm
    'altura_maxima_mueble': 2700,   # mm (límite práctico sin escala)
    'ancho_minimo_mueble': 300,     # mm
    'ancho_maximo_mueble': 5000,    # mm (se divide en módulos)
    'profundidad_minima': 200,      # mm
    'profundidad_maxima': 700       # mm
}

# =====================================================
# HERRAJES Y ACCESORIOS
# =====================================================

HERRAJES = {
    'bisagra_cazoleta': {
        'cantidad_por_puerta': 3,  # Estándar
        'precio_unitario': 500     # ARS por bisagra
    },
    'corredera_cajon': {
        'tipo': 'telescópica',
        'precio_por_par': 2500     # ARS
    },
    'riel_puerta_corrediza': {
        'tipo': 'aluminio',
        'precio_por_metro': 3500   # ARS
    },
    'barra_colgar': {
        'tipo': 'cromada',
        'precio_por_metro': 1200   # ARS
    },
    'manija': {
        'tipo': 'boton',
        'precio_unitaria': 800     # ARS
    }
}

# =====================================================
# FUNCIONES DE VALIDACIÓN
# =====================================================

def validar_dimensiones(alto, ancho, profundidad, tipo_mueble='placard'):
    """
    Valida que las dimensiones del mueble sean correctas y realistas
    
    Args:
        alto (float): Altura en mm
        ancho (float): Ancho en mm
        profundidad (float): Profundidad en mm
        tipo_mueble (str): Tipo de mueble
    
    Returns:
        tuple: (bool, str) - (es_valido, mensaje)
    """
    errores = []
    
    # Validar altura
    if alto < LIMITES_GENERALES['altura_minima_mueble']:
        errores.append(f"Altura muy baja. Mínimo: {LIMITES_GENERALES['altura_minima_mueble']}mm")
    if alto > LIMITES_GENERALES['altura_maxima_mueble']:
        errores.append(f"Altura muy alta. Máximo: {LIMITES_GENERALES['altura_maxima_mueble']}mm")
    
    # Validar ancho
    if ancho < LIMITES_GENERALES['ancho_minimo_mueble']:
        errores.append(f"Ancho muy estrecho. Mínimo: {LIMITES_GENERALES['ancho_minimo_mueble']}mm")
    if ancho > LIMITES_GENERALES['ancho_maximo_mueble']:
        errores.append(f"Ancho muy grande. Máximo: {LIMITES_GENERALES['ancho_maximo_mueble']}mm")
    
    # Validar profundidad
    if profundidad < LIMITES_GENERALES['profundidad_minima']:
        errores.append(f"Profundidad muy pequeña. Mínimo: {LIMITES_GENERALES['profundidad_minima']}mm")
    if profundidad > LIMITES_GENERALES['profundidad_maxima']:
        errores.append(f"Profundidad muy grande. Máximo: {LIMITES_GENERALES['profundidad_maxima']}mm")
    
    # Validar profundidad según tipo
    if tipo_mueble in PROFUNDIDADES_ESTANDAR:
        prof_estandar = PROFUNDIDADES_ESTANDAR[tipo_mueble]
        if abs(profundidad - prof_estandar) > 100:
            errores.append(
                f"ADVERTENCIA: Profundidad inusual para {tipo_mueble}. "
                f"Estándar: {prof_estandar}mm, indicado: {profundidad}mm"
            )
    
    if errores:
        return False, "\n".join(errores)
    
    return True, "Dimensiones válidas"


def calcular_cantidad_divisiones(ancho_total, ancho_maximo_seccion=1000):
    """
    Calcula en cuántas secciones dividir el mueble
    
    Args:
        ancho_total (float): Ancho total en mm
        ancho_maximo_seccion (float): Ancho máximo por sección
    
    Returns:
        int: Cantidad de divisiones verticales necesarias
    """
    if ancho_total <= ancho_maximo_seccion:
        return 0  # Sin divisiones
    
    # Calcular divisiones necesarias
    num_secciones = int(ancho_total / ancho_maximo_seccion) + 1
    return num_secciones - 1  # Divisiones = secciones - 1


def calcular_cantidad_estantes(altura_disponible, separacion=None):
    """
    Calcula cuántos estantes entran en un espacio
    
    Args:
        altura_disponible (float): Altura en mm
        separacion (float): Separación entre estantes (None = usar típica)
    
    Returns:
        int: Cantidad de estantes que entran
    """
    if separacion is None:
        separacion = ESTANTE_CONFIG['separacion_tipica']
    
    # Restar un poco de margen
    altura_util = altura_disponible - 100
    
    cantidad = int(altura_util / separacion)
    return max(0, cantidad)


# =====================================================
# TEST DEL MÓDULO
# =====================================================

if __name__ == "__main__":
    print("="*60)
    print("REGLAS DE CARPINTERÍA - TEST")
    print("="*60)
    
    # Test 1: Validar dimensiones correctas
    print("\n1. Validando placard estándar (2500x3000x600):")
    valido, msg = validar_dimensiones(2500, 3000, 600, 'placard')
    print(f"   Válido: {valido}")
    print(f"   Mensaje: {msg}")
    
    # Test 2: Validar dimensiones incorrectas
    print("\n2. Validando mueble muy alto (3500x1000x500):")
    valido, msg = validar_dimensiones(3500, 1000, 500)
    print(f"   Válido: {valido}")
    print(f"   Mensaje: {msg}")
    
    # Test 3: Calcular divisiones
    print("\n3. Calculando divisiones para ancho 3000mm:")
    divisiones = calcular_cantidad_divisiones(3000)
    print(f"   Divisiones necesarias: {divisiones}")
    print(f"   Secciones resultantes: {divisiones + 1}")
    
    # Test 4: Calcular estantes
    print("\n4. Calculando estantes para 2000mm de altura:")
    estantes = calcular_cantidad_estantes(2000)
    print(f"   Cantidad de estantes: {estantes}")
    
    print("\n" + "="*60)
    print("✅ Módulo de reglas cargado correctamente")
    print("="*60)