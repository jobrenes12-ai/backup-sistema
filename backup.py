import os
import tarfile
import datetime
import socket

def banner():
    print("="*60)
    print("       BYUTECH CloudBackup Node - Automated Backup       ")
    print("="*60)

def create_backup(source_dir, output_dir):
    """
    Comprime una carpeta crítica en un archivo .tar.gz con registro de fecha y host.
    """
    # 1. Validación de seguridad: ¿Existe la carpeta de origen?
    if not os.path.exists(source_dir):
        print(f"[-] Error: La ruta origen '{source_dir}' no existe.")
        return None
        
    # 2. Automatización: Si la carpeta de destino no existe, BYUTECH la crea
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    # 3. Formateo de nombres profesional usando la fecha y el nombre del equipo
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    hostname = socket.gethostname()
    backup_filename = f"backup_{hostname}_{timestamp}.tar.gz"
    final_output_path = os.path.join(output_dir, backup_filename)
    
    print(f"[*] Iniciando respaldo de: {source_dir}")
    try:
        # 4. Proceso de compresión en formato de servidor (.tar.gz)
        with tarfile.open(final_output_path, "w:gz") as tar:
            tar.add(source_dir, arcname=os.path.basename(source_dir))
        print(f"[+] Respaldo empaquetado con éxito: {final_output_path}")
        return final_output_path
    except Exception as e:
        print(f"[-] Error crítico durante la compresión: {e}")
        return None

def main():
    banner()
    
    # RUTAS DE PRUEBA:
    # 'carpeta_a_respaldar': La carpeta que queremos salvar (vamos a usar la de netshield para probar)
    # 'carpeta_destino_respaldos': Dónde queremos guardar el paquete final comprimido
    carpeta_a_respaldar = r"D:\netshield-sistema" 
    carpeta_destino_respaldos = r"D:\BYUTECH-Backups"
    
    archivo_generado = create_backup(carpeta_a_respaldar, carpeta_destino_respaldos)
    
    if archivo_generado:
        print("\n[+] Módulo local completado con éxito.")
        print("[*] BYUTECH Core listo para integración de API remota.")

if __name__ == "__main__":
    main()