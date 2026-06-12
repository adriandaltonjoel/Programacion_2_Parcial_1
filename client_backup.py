import socket
import os

# Configuración del cliente (debe coincidir con el servidor)
HOST = '127.0.0.1'
PUERTO = 5000
ARCHIVO_ORIGEN = "repuestos.json"
BUFFER_SIZE = 4096

def enviar_backup():
    print("========================================")
    print("   CLIENTE DE RESPALDO DE INVENTARIO")
    print("========================================")

    # 1. Validación previa: Verificar si el archivo existe
    if not os.path.exists(ARCHIVO_ORIGEN):
        print(f"Error: El archivo '{ARCHIVO_ORIGEN}' no existe.")
        print("Primero debes generar datos usando el sistema principal.")
        return

    # 2. Intentar la conexión y el envío por Sockets
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        print(f"Conectando al servidor en {HOST}:{PUERTO}...")
        cliente.connect((HOST, PUERTO))
        print("[CONECTADO] Conexión establecida con éxito.")

        # Abrimos el archivo JSON en modo lectura binaria ('rb')
        with open(ARCHIVO_ORIGEN, 'rb') as archivo:
            print(f"[ENVIANDO] Transmitiendo '{ARCHIVO_ORIGEN}' al servidor...")
            while True:
                bloque = archivo.read(BUFFER_SIZE)
                if not bloque:
                    # Llegamos al final del archivo
                    break
                cliente.sendall(bloque)
        
        # Le indicamos al servidor que terminamos de enviar datos (cierre parcial)
        cliente.shutdown(socket.SHUT_WR)
        print("[ENVÍO COMPLETO] Esperando respuesta del servidor...")

        # Esperamos la respuesta de confirmación del servidor
        respuesta = cliente.recv(BUFFER_SIZE).decode('utf-8')
        if respuesta == "OK_RESPALDO_EXITOSO":
            print("\n¡¡¡PROCESO COMPLETADO CON ÉXITO!!!")
            print("El servidor ha confirmado la recepción correcta del backup.")
        else:
            print("\n[ALERTA] El archivo se envió pero no se recibió la confirmación estándar.")

    except ConnectionRefusedError:
        print("\n[ERROR] No se pudo conectar al servidor.")
        print("Asegúrate de que 'server_backup.py' esté ejecutándose antes que el cliente.")
    except Exception as e:
        print(f"\n[ERROR] Ocurrió un fallo inesperado: {e}")
    finally:
        cliente.close()
        print("Conexión cerrada.")

if __name__ == "__main__":
    enviar_backup()