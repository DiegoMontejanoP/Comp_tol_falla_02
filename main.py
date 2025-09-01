import time
import os
import threading
# Función para realizar la copia de seguridad en un archivo de texto
def backup_file():
    while True:
        try:
            # Leer el contenido del archivo "texto.txt"
            with open("texto.txt", "r") as file:
                content = file.read()
            # Guardar el contenido en el archivo de backup "backup.txt"
            with open("backup.txt", "w") as backup:
                backup.write(content)
            print("Backup realizado con éxito en backup.txt.")
        except Exception as e:
            print(f"Error al realizar el backup: {e}")
# Esperar 5 segundos antes de la próxima copia
        time.sleep(5)
# Función principal
def main():
    # Verificar si el archivo "texto.txt" existe, si no, crearlo
    if not os.path.exists("texto.txt"):
        with open("texto.txt", "w") as file:
            file.write("")
        # Iniciar el hilo para realizar el backup
    backup_thread = threading.Thread(target=backup_file)
    backup_thread.daemon = True # El hilo se detendrá cuando el programa principal se detenga
    backup_thread.start()
    print("El programa de backup está en ejecución. Presiona Ctrl+C para detenerlo.")
    try:
        # Mantener el programa principal en ejecución
        while True:
            time.sleep(1)
    except KeyboardInterrupt:

#test
        print("\nPrograma detenido manualmente.")
if __name__ == "__main__":
    main()