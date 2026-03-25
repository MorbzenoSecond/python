import ast
import os
import pickle
import subprocess
import xml.etree.ElementTree as ET

# --- 1. Credenciales Expuestas ---
admin_password = "SuperSecret123!"
db_passwd = 'root_password_2024'

def procesar_datos():
    # --- 2. Inyección de SQL (Concatenación y format) ---
    usuario_id = "10 or 1=1"
    query1 = "SELECT * FROM usuarios WHERE id = " + usuario_id
    query2 = "SELECT * FROM pagos WHERE id = {}".format(usuario_id)
    
    # --- 3. Uso de eval() ---
    comando_usuario = "print('Hacked!')"
    eval(comando_usuario)

def manejo_archivos():
    # --- 4. Pickle Inseguro ---
    with open("datos.pkl", "rb") as f:
        datos = pickle.load(f)

    # --- 5. XML vulnerable a XXE ---
    tree = ET.parse("config.xml")

def ejecucion_comandos():
    # --- 6. Comandos de Sistema Peligrosos ---
    nombre_archivo = "archivo.txt; rm -rf /"
    os.system("ls " + nombre_archivo)
    
    # --- 7. Subprocess inseguro ---
    subprocess.Popen("cat " + nombre_archivo, shell=True)

if __name__ == "__main__":
    procesar_datos()
    manejo_archivos()
    ejecucion_comandos()