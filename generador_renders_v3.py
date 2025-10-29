import os
from openai import OpenAI
import requests
from PIL import Image
from io import BytesIO

class GeneradorRendersV3:
    """Genera renders fotorrealistas sincronizados con los planos técnicos"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    def generar_render_placard(self, ancho_cm, alto_cm, prof_cm, color, cant_puertas, distribucion_interna, filepath):
        """
        Genera render que coincide EXACTAMENTE con el plano técnico
        
        Args:
            ancho_cm: Ancho en cm
            alto_cm: Alto en cm
            prof_cm: Profundidad en cm
            color: Color del mueble
            cant_puertas: Cantidad de puertas
            distribucion_interna: Dict con la misma distribución del plano
            filepath: Ruta donde guardar
        """
        
        # Crear prompt MUY específico basado en la distribución real
        prompt = self._crear_prompt_sincronizado(
            ancho_cm, alto_cm, prof_cm, color, cant_puertas, distribucion_interna
        )
        
        print(f"\n🎨 Generando render sincronizado con el plano...")
        print(f"📝 Prompt: {prompt[:150]}...\n")
        
        try:
            response = self.client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size="1024x1024",
                quality="standard",
                n=1
            )
            
            image_url = response.data[0].url
            image_response = requests.get(image_url)
            image = Image.open(BytesIO(image_response.content))
            image.save(filepath)
            
            print(f"✅ Render sincronizado generado: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"⚠️  Error con DALL-E (usando placeholder): {str(e)}")
            return self._crear_placeholder_mejorado(filepath, ancho_cm, alto_cm, color, distribucion_interna)
    
    def _crear_prompt_sincronizado(self, ancho, alto, prof, color, puertas, dist):
        """Crea prompt ULTRA específico que coincide con el plano"""
        
        # Convertir dimensiones
        ancho_m = ancho / 100
        alto_m = alto / 100
        prof_m = prof / 100
        
        cant_secciones = dist['divisiones_verticales'] + 1
        
        # Describir distribución interna detalladamente
        descripcion_interior = []
        
        for i in range(cant_secciones):
            seccion_desc = f"Section {i+1}:"
            
            # Barras para colgar
            if i in dist['barras_colgar']:
                seccion_desc += " hanging rod with clothes space"
            
            # Cajones
            if i in dist['cajones']:
                cant_cajones = len(dist['cajones'][i])
                seccion_desc += f", {cant_cajones} drawers at bottom"
            
            # Estantes
            if i < len(dist['estantes_por_seccion']) and dist['estantes_por_seccion'][i]:
                cant_estantes = len(dist['estantes_por_seccion'][i])
                seccion_desc += f", {cant_estantes} shelves"
            
            descripcion_interior.append(seccion_desc)
        
        interior_text = "; ".join(descripcion_interior)
        
        # Mapeo de colores a términos arquitectónicos
        color_map = {
            'blanco': 'white matte melamine',
            'negro': 'black matte melamine',
            'gris': 'gray matte melamine',
            'roble': 'light oak wood texture melamine',
            'cerezo': 'cherry wood texture melamine',
            'cedro': 'cedar wood texture melamine'
        }
        material_desc = color_map.get(color.lower(), f'{color} matte melamine')
        
        prompt = f"""Professional architectural render of a modern built-in wardrobe with OPEN SLIDING DOORS showing the complete interior organization.

EXACT SPECIFICATIONS (must match technical blueprint):
- Total dimensions: {ancho_m:.2f}m wide × {alto_m:.2f}m high × {prof_m:.2f}m deep
- Material: {material_desc}, smooth finish
- {puertas} sliding doors OPEN to show interior
- Interior divided into {cant_secciones} vertical sections

INTERIOR LAYOUT (critical - must be visible):
{interior_text}

VISUAL REQUIREMENTS:
- 3/4 perspective view showing open wardrobe with visible interior
- Doors positioned open/slid to the sides
- Clear view of all internal divisions, shelves, hanging rods, and drawers
- Professional architectural lighting (soft ambient + subtle spotlights)
- Photorealistic materials and textures
- Modern residential setting with neutral wall background
- Clean, organized interior showing the functional layout
- Realistic shadows and depth

STYLE:
- Architectural visualization quality (3ds Max/V-Ray style)
- Interior design photography aesthetic
- Professional furniture catalog presentation
- Sharp details, high contrast, realistic materials

IMPORTANT: Show the wardrobe with doors OPEN to display the complete interior organization matching the technical plans. No text or labels in image."""

        return prompt
    
    def _crear_placeholder_mejorado(self, filepath, ancho, alto, color, dist):
        """Crea placeholder visual mejorado si DALL-E falla"""
        from PIL import Image, ImageDraw, ImageFont
        
        img = Image.new('RGB', (1024, 1024), color='#f0f0f0')
        draw = ImageDraw.Draw(img)
        
        # Colores según material
        color_map = {
            'blanco': '#FAFAFA',
            'negro': '#2C2C2C',
            'gris': '#808080',
            'roble': '#D4A574',
            'cerezo': '#B85450',
            'cedro': '#A67B5B'
        }
        color_fill = color_map.get(color.lower(), '#F5F5F5')
        
        # Dibujar marco del placard
        margen = 80
        placard_w = 1024 - 2*margen
        placard_h = int(placard_w * (alto / ancho))
        y_start = (1024 - placard_h) // 2
        
        # Fondo del placard
        draw.rectangle([margen, y_start, margen + placard_w, y_start + placard_h],
                      fill=color_fill, outline='black', width=3)
        
        # Divisiones verticales
        cant_secciones = dist['divisiones_verticales'] + 1
        seccion_w = placard_w / cant_secciones
        
        for i in range(1, cant_secciones):
            x = margen + int(i * seccion_w)
            draw.line([(x, y_start), (x, y_start + placard_h)], fill='black', width=2)
        
        # Dibujar elementos internos simplificados
        for i in range(cant_secciones):
            x_sec = margen + int(i * seccion_w)
            
            # Barras para colgar
            if i in dist['barras_colgar']:
                y_barra = y_start + int(placard_h * 0.2)
                draw.line([(x_sec + 10, y_barra), (x_sec + int(seccion_w) - 10, y_barra)],
                         fill='blue', width=3)
                draw.text((x_sec + int(seccion_w/2), y_barra + 10), 'BARRA',
                         fill='blue', anchor='mm')
            
            # Cajones
            if i in dist['cajones']:
                cajon_h = 30
                for j, (cajon_y, _) in enumerate(dist['cajones'][i]):
                    y_c = y_start + placard_h - (j + 1) * cajon_h - 20
                    draw.rectangle([x_sec + 5, y_c, x_sec + int(seccion_w) - 5, y_c + cajon_h - 5],
                                  outline='red', width=2)
            
            # Estantes
            if i < len(dist['estantes_por_seccion']):
                for estante_y in dist['estantes_por_seccion'][i]:
                    y_est = y_start + placard_h - int((estante_y / alto) * placard_h)
                    draw.line([(x_sec + 5, y_est), (x_sec + int(seccion_w) - 5, y_est)],
                             fill='black', width=2)
        
        # Texto informativo
        try:
            font_title = ImageFont.truetype("arial.ttf", 40)
            font_text = ImageFont.truetype("arial.ttf", 24)
        except:
            font_title = ImageFont.load_default()
            font_text = ImageFont.load_default()
        
        draw.text((512, 40), 'CARPINTERO AI', fill='black', font=font_title, anchor='mm')
        draw.text((512, 90), f'Placard {ancho}×{alto}cm - {color.upper()}',
                 fill='#666', font=font_text, anchor='mm')
        draw.text((512, 980), 'Vista interior simulada',
                 fill='#999', font=font_text, anchor='mm')
        
        img.save(filepath)
        print(f"⚠️  Generado placeholder mejorado (DALL-E no disponible): {filepath}")
        return filepath


# Test
if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    # Importar función de distribución
    import sys
    sys.path.append('.')
    from generador_planos_v3 import calcular_distribucion_interna
    
    dist = calcular_distribucion_interna(300, 250)
    
    gen = GeneradorRendersV3()
    gen.generar_render_placard(
        ancho_cm=300,
        alto_cm=250,
        prof_cm=60,
        color="blanco",
        cant_puertas=2,
        distribucion_interna=dist,
        filepath="render_v3_test.png"
    )
    print("✅ Render v3 generado: render_v3_test.png")
