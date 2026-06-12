import socket

# Configuración del servidor
HOST = '127.0.0.1'  # Localhost (para probar en la misma máquina)
PUERTO = 5000
ARCHIVO_BACKUP = "backup_repuestos.json"
BUFFER_SIZE = 4096  # Tamaño del búfer para recibir datos (4KB)

def iniciar_servidor():
    # Creamos el socket (AF_INET para IPv4, SOCK_STREAM para TCP)
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Vinculamos el socket al host y puerto
        servidor.bind((HOST, PUERTO))
        # El servidor se pone en modo escucha (máximo 1 conexión en espera)
        servidor.listen(1)
        print(f"========================================")
        print(f"   SERVIDOR DE BACKUP INICIADO")
        print(f"========================================")
        print(f"Escuchando en {HOST}:{PUERTO}...")
        print("Esperando que el cliente envíe el inventario...\n")

        while True:
            # Aceptamos la conexión del cliente
            conexion, direccion = servidor.accept()
            print(f"[CONEXIÓN] Cliente conectado desde: {direccion}")

            try:
                # Abrimos el archivo donde guardaremos el backup
                with open(ARCHIVO_BACKUP, 'wb') as archivo:
                    print("[RECIBIENDO] Transfiriendo datos del archivo...")
                    while True:
                        # Recibimos los datos en bloques de 4KB
                        datos = conexion.recv(BUFFER_SIZE)
                        if not datos:
                            # Si no hay más datos, la transferencia terminó
                            break
                        archivo.write(datos)
                
                print(f"[ÉXITO] Backup guardado correctamente como '{ARCHIVO_BACKUP}'.")
                
                # Enviamos una confirmación de éxito al cliente
                conexion.sendall("OK_RESPALDO_EXITOSO".encode('utf-8'))
                
            except Exception as e:
                print(f"[ERROR] Ocurrió un problema durante la transferencia: {e}")
            finally:
                # Cerramos la conexión con este cliente
                conexion.close()
                print("[CONEXIÓN] Cliente desconectado. Esperando nueva conexión...\n")

    except KeyboardInterrupt:
        print("\nApagando el servidor de respaldo de forma segura...")
    except Exception as e:
        print(f"Error crítico en el servidor: {e}")
    finally:
        servidor.close()

if __name__ == "__main__":
    iniciar_servidor()