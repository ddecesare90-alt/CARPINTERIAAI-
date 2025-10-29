# 🚀 CARPINTERO AI v2.0 - GUÍA DE INSTALACIÓN Y USO

## 📋 ARCHIVOS NUEVOS CREADOS

He creado los siguientes archivos que debes copiar a tu proyecto:

1. **requirements_v2.txt** - Dependencias actualizadas
2. **generador_planos.py** - Genera planos técnicos estilo AutoCAD
3. **generador_renders.py** - Genera renders con DALL-E 3
4. **calculadora_precios.py** - Calcula precios completos en ARS
5. **app_web_v2.py** - Aplicación Flask rediseñada

## 🔧 INSTALACIÓN

### Paso 1: Instalar nuevas dependencias

Abre tu terminal en la carpeta del proyecto y ejecuta:

```bash
pip install -r requirements_v2.txt --break-system-packages
```

O instala manualmente:
```bash
pip install flask matplotlib pillow numpy --break-system-packages
```

### Paso 2: Copiar archivos

Copia estos archivos nuevos a tu carpeta:
- `requirements_v2.txt`
- `generador_planos.py`
- `generador_renders.py`
- `calculadora_precios.py`
- `app_web_v2.py`

### Paso 3: Verificar tu API Key de OpenAI

Asegúrate que tu archivo `.env` tenga:
```
OPENAI_API_KEY=tu_api_key_aqui
```

## 🎯 EJECUTAR LA APLICACIÓN

### Opción A: Ejecutar la app completa

```bash
python app_web_v2.py
```

Luego abre tu navegador en: **http://localhost:5000**

### Opción B: Probar componentes individuales

#### Probar generador de planos:
```bash
python generador_planos.py
```
Genera: `plano_test.png`

#### Probar generador de renders:
```bash
python generador_renders.py
```
Genera: `render_test.png` (requiere API Key válida)

#### Probar calculadora de precios:
```bash
python calculadora_precios.py
```
Muestra cálculo de ejemplo en consola

## 📱 CÓMO USAR LA APLICACIÓN

1. **Abre** http://localhost:5000 en tu navegador
2. **Escribe** la descripción del mueble, ejemplo:
   - "Necesito un placard blanco de 3m x 2.5m con 2 puertas corredizas"
   - "Quiero un placard de 2 metros de ancho por 2.40 de alto color roble con 3 puertas"
3. **Haz clic** en "Generar Presupuesto"
4. **Espera** 60-90 segundos mientras genera:
   - ✅ Plano técnico (3 vistas ortogonales)
   - ✅ Render 3D fotorrealista
   - ✅ Precio total en pesos argentinos
5. **Resultado**: Verás el plano, render y precio final

## 🎨 LO QUE VE EL CLIENTE

El cliente verá SOLO:
- 📐 **Plano técnico** profesional (estilo AutoCAD)
- 🏠 **Render 3D** del mueble (fotorrealista)
- 💰 **Precio total en ARS** (un solo número, sin desglose)

¡Ya no hay más texto largo! Solo visual + precio.

## ⚙️ PERSONALIZACIÓN DE PRECIOS

Para ajustar precios, edita el archivo `calculadora_precios.py`:

```python
PRECIOS = {
    # Materiales por placa
    'melamina18_blanco': 45000,  # ← Cambia estos valores
    'melamina18_negro': 48000,
    
    # Servicios
    'flete': 25000,
    'mano_obra_dia': 50000,
    
    # Márgenes de ganancia
    'margen_materiales': 1.30,  # 30% ganancia sobre materiales
    'margen_herrajes': 1.25,     # 25% ganancia sobre herrajes
}
```

## 🐛 SOLUCIÓN DE PROBLEMAS

### Error: "Module not found"
```bash
pip install [nombre-modulo] --break-system-packages
```

### Error: "No module named 'agentes'"
Asegúrate que estás ejecutando desde la carpeta correcta que contiene la carpeta `agentes/`

### Renders no se generan (placeholder)
- Verifica que tu OPENAI_API_KEY esté en `.env`
- Verifica que tengas créditos en tu cuenta de OpenAI
- El sistema creará placeholders si DALL-E falla

### Planos no se ven bien
- Instala matplotlib: `pip install matplotlib --break-system-packages`
- Los planos se guardan en la carpeta `static/`

## 📊 ESTRUCTURA DE CARPETAS

```
CARPINTERIA AI/
├── agentes/
│   ├── agente_consultor.py
│   └── agente_disenador.py
├── calculadoras/
│   ├── despiece.py
│   └── herrajes.py
├── static/               ← Se crea automáticamente
│   ├── plano_*.png
│   └── render_*.png
├── .env
├── generador_planos.py   ← NUEVO
├── generador_renders.py  ← NUEVO
├── calculadora_precios.py ← NUEVO
├── app_web_v2.py         ← NUEVO
└── requirements_v2.txt   ← NUEVO
```

## 🚀 PRÓXIMOS PASOS RECOMENDADOS

1. ✅ **Probar la aplicación** con varios ejemplos
2. ✅ **Ajustar precios** según tu mercado
3. ✅ **Mejorar prompts** de los agentes si es necesario
4. ⏭️ **Agregar más tipos de muebles** (mesas, cocinas, etc.)
5. ⏭️ **Exportar a PDF** los presupuestos
6. ⏭️ **Base de datos** para guardar presupuestos
7. ⏭️ **Sistema de usuarios** y autenticación
8. ⏭️ **Deploy en la nube** (Railway, Render, etc.)

## 💡 TIPS

- El sistema tarda 60-90 segundos porque usa IA para procesar todo
- Los renders de DALL-E consumen créditos de OpenAI (~$0.04 por imagen)
- Puedes deshabilitar DALL-E temporalmente (usará placeholders)
- Las imágenes generadas se guardan en `static/` y se pueden reutilizar

## 📞 SOPORTE

Si algo no funciona:
1. Verifica que todos los archivos estén en su lugar
2. Revisa la consola para ver errores específicos
3. Asegúrate que todas las dependencias estén instaladas
4. Verifica tu API Key de OpenAI

---

¡Listo! Tu sistema profesional está completo. 🎉

Para ejecutar: `python app_web_v2.py`
