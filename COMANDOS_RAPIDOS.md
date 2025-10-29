# 🚀 COMANDOS RÁPIDOS - COPIAR Y PEGAR

## 📥 PASO 1: INSTALAR DEPENDENCIAS

Copia y pega este comando en tu terminal (PowerShell):

```powershell
pip install flask matplotlib pillow numpy --break-system-packages
```

## 🧪 PASO 2: PROBAR QUE TODO FUNCIONA

```powershell
python test_sistema.py
```

## ▶️ PASO 3: EJECUTAR LA APLICACIÓN

```powershell
python app_web_v2.py
```

Luego abre en tu navegador: http://localhost:5000

---

## 📍 UBICACIÓN DE LOS ARCHIVOS

Los archivos nuevos deben estar en:
```
C:\Users\Usuario\Desktop\2. APP IA\VS CODE\CARPINTERIA AI\
```

---

## 🔄 SI NECESITAS REINSTALAR TODO

```powershell
pip uninstall flask matplotlib pillow numpy -y
pip install flask matplotlib pillow numpy --break-system-packages
```

---

## 🛑 PARA DETENER EL SERVIDOR

Presiona: `Ctrl + C` en la terminal

---

## 🔍 VER SI EL SERVIDOR ESTÁ CORRIENDO

Busca en la terminal algo como:
```
* Running on http://127.0.0.1:5000
* Running on http://192.168.x.x:5000
```

---

## 📁 VER ARCHIVOS GENERADOS

```powershell
dir static
```

O abre la carpeta:
```
C:\Users\Usuario\Desktop\2. APP IA\VS CODE\CARPINTERIA AI\static\
```

---

## 🧹 LIMPIAR ARCHIVOS GENERADOS

```powershell
del static\*.png
```

---

## ✅ VERIFICAR QUE PYTHON ESTÁ INSTALADO

```powershell
python --version
```

Debería mostrar: `Python 3.13.x`

---

## 🔑 VERIFICAR API KEY

```powershell
type .env
```

Debería mostrar:
```
OPENAI_API_KEY=sk-...
```

---

## 📊 VER ESTRUCTURA DEL PROYECTO

```powershell
tree /F
```

O simplemente:
```powershell
dir
```

---

## 🚨 SI HAY ERROR DE PUERTO OCUPADO

```powershell
netstat -ano | findstr :5000
```

Para matar el proceso (reemplaza [PID] con el número):
```powershell
taskkill /PID [PID] /F
```

---

## 💾 HACER BACKUP DEL PROYECTO

```powershell
cd ..
Compress-Archive -Path "CARPINTERIA AI" -DestinationPath "CARPINTERIA_AI_backup_$(Get-Date -Format 'yyyyMMdd').zip"
```

---

## 🔄 ACTUALIZAR DEPENDENCIAS

```powershell
pip install --upgrade flask matplotlib pillow numpy openai crewai --break-system-packages
```

---

## 📝 VER LOGS EN TIEMPO REAL

Los logs aparecen automáticamente en la terminal donde ejecutaste:
```powershell
python app_web_v2.py
```

---

## 🎯 COMANDOS ÚTILES DURANTE DESARROLLO

### Ver procesos de Python:
```powershell
tasklist | findstr python
```

### Limpiar caché de Python:
```powershell
del /S /Q __pycache__
del /S /Q *.pyc
```

### Reiniciar rápido:
```powershell
# Presiona Ctrl+C para detener
# Luego vuelve a ejecutar:
python app_web_v2.py
```

---

## 💡 ATAJOS DE TECLADO EN LA TERMINAL

- `Ctrl + C` - Detener servidor
- `Ctrl + L` - Limpiar terminal (o escribe `cls`)
- `↑` - Comando anterior
- `Tab` - Autocompletar

---

## 🌐 ACCEDER DESDE OTRO DISPOSITIVO EN TU RED

1. En la terminal donde corre el servidor, busca la IP local, ejemplo:
   ```
   * Running on http://192.168.1.100:5000
   ```

2. En otro dispositivo en la misma red WiFi, abre:
   ```
   http://192.168.1.100:5000
   ```

---

## 🐛 COMANDOS DE DEBUGGING

### Ver variables de entorno:
```powershell
Get-ChildItem Env:
```

### Ver contenido de un archivo Python:
```powershell
type app_web_v2.py
```

### Buscar errores en logs:
Los verás directamente en la terminal donde corre el servidor

---

## ✨ COMANDO TODO-EN-UNO

Para instalar, probar y ejecutar todo de una vez:

```powershell
pip install -r requirements_v2.txt --break-system-packages; python test_sistema.py; python app_web_v2.py
```

---

## 📞 SI ALGO NO FUNCIONA

1. Copia el error completo de la terminal
2. Verifica que estás en la carpeta correcta:
   ```powershell
   pwd
   ```
   Debería mostrar: `...\CARPINTERIA AI`

3. Verifica que los archivos están presentes:
   ```powershell
   dir *.py
   ```

---

¡Listo! Con estos comandos tienes todo lo necesario para trabajar con el sistema. 🚀
