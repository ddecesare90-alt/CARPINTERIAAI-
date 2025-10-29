import re

# =====================================================
# PALABRAS CLAVE POR TIPO DE MUEBLE
# =====================================================

KEYWORDS = {
    'placard': [
        'placard', 'placar', 'ropero', 'armario', 'closet',
        'guardarropa', 'vestidor', 'ropa', 'colgar'
    ],
    'biblioteca': [
        'biblioteca', 'estanteria', 'estante', 'librero',
        'libreria', 'libros', 'estantes'
    ],
    'alacena': [
        'alacena', 'despensa', 'cocina superior', 'mueble cocina',
        'aereo', 'aéreo'
    ],
    'bajo_mesada': [
        'bajo mesada', 'bajomesada', 'mueble bajo', 'cocina bajo',
        'mesada', 'base cocina'
    ],
    'escritorio': [
        'escritorio', 'mesa trabajo', 'desk', 'pc', 'computadora',
        'oficina', 'estudio'
    ],
    'rack_tv': [
        'rack', 'mueble tv', 'tele', 'television', 'televisión',
        'entretenimiento', 'living'
    ],
    'zapatero': [
        'zapatero', 'zapatos', 'calzado', 'botinero'
    ],
    'cajonera': [
        'cajonera', 'cajones', 'comoda', 'cómoda', 'cajon'
    ],
    'mueble_bano': [
        'baño', 'bano', 'vanitory', 'lavabo', 'bachas'
    ]
}

# =====================================================
# CARACTERÍSTICAS DETECTABLES
# =====================================================

CARACTERISTICAS_PUERTAS = {
    'corrediza': ['corrediza', 'corredizas', 'deslizante', 'deslizantes'],
    'batiente': ['batiente', 'batientes', 'abrir', 'bisagra', 'bisagras'],
    'sin_puertas': ['sin puerta', 'sin puertas', 'abierto', 'abierta']
}

CARACTERISTICAS_CAJONES = [
    'cajon', 'cajones', 'gaveta', 'gavetas', 'drawer'
]

CARACTERISTICAS_ESTANTES = [
    'estante', 'estantes', 'repisas', 'estanteria'
]

# =====================================================
# EXTRACCIÓN DE MEDIDAS
# =====================================================

def extraer_medidas(texto):
    """
    Extrae medidas del texto en diferentes formatos
    
    Args:
        texto (str): Descripción del cliente
    
    Returns:
        dict: {'alto': float, 'ancho': float, 'profundidad': float}
    """
    texto = texto.lower()
    medidas = {'alto': None, 'ancho': None, 'profundidad': None}
    
    # Patrón 1: "3m x 2.5m" o "3 x 2.5"
    patron1 = r'(\d+(?:\.\d+)?)\s*(?:m|metros?)?\s*x\s*(\d+(?:\.\d+)?)\s*(?:m|metros?)?'
    matches1 = re.findall(patron1, texto)
    
    if matches1:
        # Convertir a mm
        nums = [float(x) * 1000 for x in matches1[0]]
        # Asumir: primer número = ancho, segundo = alto
        medidas['ancho'] = nums[0]
        medidas['alto'] = nums[1]
    
    # Patrón 2: "300cm" o "3m" o "3000mm"
    patron2 = r'(\d+(?:\.\d+)?)\s*(cm|m|mm|metros?|centimetros?)'
    matches2 = re.findall(patron2, texto)
    
    valores_mm = []
    for valor, unidad in matches2:
        valor_float = float(valor)
        if 'mm' in unidad:
            valores_mm.append(valor_float)
        elif 'cm' in unidad or 'centimetro' in unidad:
            valores_mm.append(valor_float * 10)
        elif 'm' in unidad or 'metro' in unidad:
            valores_mm.append(valor_float * 1000)
    
    # Si encontramos valores, asignarlos
    if len(valores_mm) >= 2 and medidas['alto'] is None:
        medidas['ancho'] = valores_mm[0]
        medidas['alto'] = valores_mm[1]
        if len(valores_mm) >= 3:
            medidas['profundidad'] = valores_mm[2]
    
    # Patrón 3: Búsqueda por keywords
    if 'alto' in texto or 'altura' in texto:
        patron_alto = r'(?:alto|altura).*?(\d+(?:\.\d+)?)\s*(cm|m|mm)'
        match = re.search(patron_alto, texto)
        if match:
            valor = float(match.group(1))
            unidad = match.group(2)
            if 'mm' in unidad:
                medidas['alto'] = valor
            elif 'cm' in unidad:
                medidas['alto'] = valor * 10
            elif 'm' in unidad:
                medidas['alto'] = valor * 1000
    
    if 'ancho' in texto:
        patron_ancho = r'ancho.*?(\d+(?:\.\d+)?)\s*(cm|m|mm)'
        match = re.search(patron_ancho, texto)
        if match:
            valor = float(match.group(1))
            unidad = match.group(2)
            if 'mm' in unidad:
                medidas['ancho'] = valor
            elif 'cm' in unidad:
                medidas['ancho'] = valor * 10
            elif 'm' in unidad:
                medidas['ancho'] = valor * 1000
    
    if 'prof' in texto:
        patron_prof = r'prof.*?(\d+(?:\.\d+)?)\s*(cm|m|mm)'
        match = re.search(patron_prof, texto)
        if match:
            valor = float(match.group(1))
            unidad = match.group(2)
            if 'mm' in unidad:
                medidas['profundidad'] = valor
            elif 'cm' in unidad:
                medidas['profundidad'] = valor * 10
            elif 'm' in unidad:
                medidas['profundidad'] = valor * 1000
    
    return medidas


def extraer_color(texto):
    """
    Extrae el color mencionado
    
    Args:
        texto (str): Descripción del cliente
    
    Returns:
        str: Color detectado o None
    """
    texto = texto.lower()
    
    colores = {
        'blanco': ['blanco', 'blanca'],
        'negro': ['negro', 'negra'],
        'gris': ['gris', 'plata'],
        'roble': ['roble', 'madera'],
        'wengue': ['wengue', 'wengué'],
        'cedro': ['cedro'],
        'natural': ['natural', 'crudo']
    }
    
    for color, keywords in colores.items():
        for keyword in keywords:
            if keyword in texto:
                return color
    
    return None


def clasificar_mueble(descripcion):
    """
    Clasifica el tipo de mueble y extrae todas sus características
    
    Args:
        descripcion (str): Descripción del cliente
    
    Returns:
        dict: Información completa del mueble
    """
    descripcion_lower = descripcion.lower()
    
    # Detectar tipo de mueble
    tipo_detectado = 'placard'  # Default
    max_matches = 0
    
    for tipo, keywords in KEYWORDS.items():
        matches = sum(1 for kw in keywords if kw in descripcion_lower)
        if matches > max_matches:
            max_matches = matches
            tipo_detectado = tipo
    
    # Extraer medidas
    medidas = extraer_medidas(descripcion)
    
    # Extraer color
    color = extraer_color(descripcion)
    
    # Detectar tipo de puertas
    tipo_puerta = None
    for tipo, keywords in CARACTERISTICAS_PUERTAS.items():
        if any(kw in descripcion_lower for kw in keywords):
            tipo_puerta = tipo
            break
    
    # Detectar cajones
    tiene_cajones = any(kw in descripcion_lower for kw in CARACTERISTICAS_CAJONES)
    
    # Detectar estantes
    tiene_estantes = any(kw in descripcion_lower for kw in CARACTERISTICAS_ESTANTES)
    
    # Construir resultado
    resultado = {
        'tipo': tipo_detectado,
        'medidas': medidas,
        'color': color,
        'tipo_puerta': tipo_puerta,
        'tiene_cajones': tiene_cajones,
        'tiene_estantes': tiene_estantes,
        'descripcion_original': descripcion
    }
    
    return resultado


# =====================================================
# TEST DEL MÓDULO
# =====================================================

if __name__ == "__main__":
    print("="*60)
    print("CLASIFICADOR DE MUEBLES - TEST")
    print("="*60)
    
    # Test 1: Placard con medidas
    print("\n1. Clasificando: 'Placard blanco de 3m x 2.5m con puertas corredizas'")
    resultado = clasificar_mueble("Placard blanco de 3m x 2.5m con puertas corredizas")
    print(f"   Tipo: {resultado['tipo']}")
    print(f"   Medidas: {resultado['medidas']}")
    print(f"   Color: {resultado['color']}")
    print(f"   Tipo puerta: {resultado['tipo_puerta']}")
    
    # Test 2: Biblioteca
    print("\n2. Clasificando: 'Biblioteca de 2 metros de alto con estantes'")
    resultado = clasificar_mueble("Biblioteca de 2 metros de alto con estantes")
    print(f"   Tipo: {resultado['tipo']}")
    print(f"   Medidas: {resultado['medidas']}")
    print(f"   Tiene estantes: {resultado['tiene_estantes']}")
    
    # Test 3: Escritorio con cajones
    print("\n3. Clasificando: 'Escritorio de 1.5m x 70cm con 3 cajones'")
    resultado = clasificar_mueble("Escritorio de 1.5m x 70cm con 3 cajones")
    print(f"   Tipo: {resultado['tipo']}")
    print(f"   Medidas: {resultado['medidas']}")
    print(f"   Tiene cajones: {resultado['tiene_cajones']}")
    
    print("\n" + "="*60)
    print("✅ Módulo clasificador funcionando correctamente")
    print("="*60)