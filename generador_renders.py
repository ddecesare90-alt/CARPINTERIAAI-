import os
from openai import OpenAI
import requests
from PIL import Image
from io import BytesIO

class GeneradorRenders:
    """Genera renders fotorrealistas de muebles usando DALL-E 3"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    def generar_render_placard(self, ancho_cm, alto_cm, prof_cm, color, cant_puertas, filepath):
        """
        Genera render fotorrealista de un placard
        
        Args:
            ancho_cm: Ancho en cm
            alto_cm: Alto en cm
            prof_cm: Profundidad en cm
            color: Color del mueble
            cant_puertas: Cantidad de puertas
            filepath: Ruta donde guardar la imagen
        """
        
        # Crear prompt profesional para DALL-E
        prompt = self._crear_prompt_profesional(
            ancho_cm, alto_cm, prof_cm, color, cant_puertas
        )
        
        print(f"Generando render con DALL-E 3...")
        print(f"Prompt: {prompt[:100]}...")
        
        try:
            # Generar imagen con DALL-E 3
            response = self.client.images.generate(
                model="dall-e-3",
                prompt=prompt,
                size="1024x1024",
                quality="standard",
                n=1
            )
            
            # Obtener URL de la imagen
            image_url = response.data[0].url
            
            # Descargar y guardar imagen
            image_response = requests.get(image_url)
            image = Image.open(BytesIO(image_response.content))
            image.save(filepath)
            
            print(f"✅ Render generado exitosamente: {filepath}")
            return filepath
            
        except Exception as e:
            print(f"❌ Error al generar render: {str(e)}")
            # Si falla DALL-E, crear imagen placeholder
            return self._crear_placeholder(filepath, ancho_cm, alto_cm, color)
    
    def _crear_prompt_profesional(self, ancho, alto, prof, color, puertas):
        """Crea prompt optimizado para DALL-E 3 estilo arquitectónico"""
        
        # Convertir cm a metros para descripción natural
        ancho_m = ancho / 100
        alto_m = alto / 100
        
        # Determinar tipo de puertas
        tipo_puerta = "sliding doors" if puertas >= 2 else "hinged door"
        
        prompt = f"""Professional architectural render of a modern built-in wardrobe (placard). 
Photorealistic 3D visualization in the style of 3ds Max or V-Ray.

SPECIFICATIONS:
- Width: {ancho_m:.1f} meters ({ancho}cm)
- Height: {alto_m:.1f} meters ({alto}cm)  
- {puertas} {tipo_puerta}
- Material: {color} melamine finish, smooth matte surface
- Modern minimalist design

STYLE:
- Professional architectural render
- Clean studio lighting with soft shadows
- Neutral background (light gray wall)
- Slight perspective view showing depth
- High-quality materials and realistic textures
- Contemporary residential interior style

TECHNICAL QUALITY:
- Photorealistic rendering
- Professional furniture visualization
- Sharp details and clean lines
- Subtle ambient occlusion
- No text, labels, or annotations in the image"""

        return prompt
    
    def _crear_placeholder(self, filepath, ancho, alto, color):
        """Crea imagen placeholder si DALL-E falla"""
        from PIL import Image, ImageDraw, ImageFont
        
        # Crear imagen blanca
        img = Image.new('RGB', (1024, 1024), color='white')
        draw = ImageDraw.Draw(img)
        
        # Dibujar rectángulo representando el placard
        margen = 100
        rect_coords = [margen, margen, 1024-margen, 1024-margen]
        
        # Color del mueble
        color_map = {
            'blanco': '#F5F5F5',
            'negro': '#2C2C2C', 
            'gris': '#808080',
            'roble': '#C19A6B'
        }
        color_fill = color_map.get(color.lower(), '#F5F5F5')
        
        draw.rectangle(rect_coords, fill=color_fill, outline='black', width=3)
        
        # Dibujar línea divisoria para puertas
        mid_x = 1024 // 2
        draw.line([(mid_x, margen), (mid_x, 1024-margen)], fill='black', width=2)
        
        # Texto
        try:
            font = ImageFont.truetype("arial.ttf", 30)
        except:
            font = ImageFont.load_default()
        
        text = f"PLACARD {ancho}x{alto}cm\n{color.upper()}"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        text_x = (1024 - text_width) // 2
        text_y = (1024 - text_height) // 2
        
        draw.text((text_x, text_y), text, fill='black', font=font, align='center')
        
        img.save(filepath)
        print(f"⚠️  Generado placeholder (DALL-E no disponible): {filepath}")
        return filepath


# Test
if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    gen = GeneradorRenders()
    gen.generar_render_placard(
        ancho_cm=300,
        alto_cm=250,
        prof_cm=60,
        color="blanco",
        cant_puertas=2,
        filepath="render_test.png"
    )
    print("Render generado: render_test.png")
