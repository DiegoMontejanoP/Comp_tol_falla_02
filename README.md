<span style="color:lightblue">Application Checkpoints</span>.

<span style="color:lightblue">Capturas</span>.
![0201](https://drive.google.com/uc?id=17pa8SJ_ifwJNyhbWE3kp1wlytViYxp-8)
![0202](https://drive.google.com/uc?id=1oSApTVT3egzTrzIgLxJmtUZlgba12OG4)
Empiezan los archivos vacíos, en caso de no existir backup.txt se crea

![0203](https://drive.google.com/uc?id=1wL63cItnWRftN7uS04myygPP5pXLxSKf)
Se aplica el guardado cada 5 segundos

![0204](https://drive.google.com/uc?id=1PRj1azslFqmJ2L_D6pb6_Y5kxuz2fcTa)
Antes del siguiente backup

![0205](https://drive.google.com/uc?id=1xHbPLHjisC29OGyyEBg20rZ1bjXcgTU2)
Después, aunque en interfaz no se muestre instantáneamente se nota con los meta datos

<span style="color:lightblue">Introducción</span>.

Los application checkpoints (puntos de control de aplicaciones) son mecanismos utilizados para
guardar el estado de una aplicación en un momento determinado. Estos puntos de control son
útiles para recuperar el estado de la aplicación en caso de fallos, reinicios o interrupciones.
Conceptos Clave
Definición:
Un checkpoint es una instantánea del estado de una aplicación en un momento específico.
Incluye datos en memoria, configuraciones y el estado de las tareas en ejecución.
Objetivos:
1. Recuperación ante fallos: Permite restaurar la aplicación a un estado consistente
después de un fallo.
2. Eficiencia: Reduce el tiempo de recuperación al evitar la necesidad de reiniciar la
aplicación desde cero.
3. Persistencia: Facilita la continuidad de tareas largas o críticas.
Implementación:
• Serialización: Los datos se serializan (por ejemplo, usando pickle en Python) y se
guardan en un archivo o base de datos.
• Intervalos de guardado: Los checkpoints pueden realizarse en intervalos regulares o en
puntos específicos de la ejecución.
• Recuperación: Al reiniciar, la aplicación carga el último checkpoint para continuar desde
donde se detuvo.

Aplicaciones Prácticas
Sistemas distribuidos:
En entornos como Apache Spark, los checkpoints se utilizan para guardar el estado de los
cálculos distribuidos.
Esto permite recuperar el trabajo en caso de fallos en los nodos.
Bases de datos:
Las bases de datos utilizan checkpoints para guardar transacciones y asegurar la consistencia de
los datos.

Aplicaciones de larga duración:
En aplicaciones científicas o de procesamiento de datos, los checkpoints permiten pausar y
reanudar tareas sin perder progreso.
Ventajas de los Checkpoints
• Confiabilidad: Aumenta la robustez de las aplicaciones al permitir la recuperación ante
fallos.
• Flexibilidad: Pueden adaptarse a diferentes tipos de aplicaciones y entornos.
• Eficiencia: Reduce el tiempo y los recursos necesarios para reiniciar tareas.
Desventajas
• Overhead: La creación de checkpoints consume recursos y puede ralentizar la
aplicación.
• Complejidad: Implementar un sistema de checkpoints eficiente requiere un diseño
cuidadoso.

Explicacion del codigo
El programa tiene como objetivo realizar copias de seguridad automáticas de un archivo de
texto (texto.txt) en intervalos regulares de 5 segundos. El respaldo se guarda en un archivo
llamado backup.txt, y el programa está diseñado para ejecutarse en segundo plano hasta que
se detenga manualmente.

Lectura del archivo fuente:
El programa lee el contenido del archivo texto.txt en cada iteración.

Si el archivo no existe, el programa lo crea automáticamente.
Copia de seguridad:
El contenido de texto.txt se copia en un archivo de respaldo llamado backup.txt.
La copia se realiza cada 5 segundos, sin necesidad de intervención.
Ejecución en segundo plano:
El programa utiliza el módulo threading para ejecutar la función de copia de seguridad en un
hilo separado.
Esto permite que el programa principal permanezca activo y pueda ser detenido manualmente.
Detención manual:
El programa se detiene cuando el se presiona Ctrl+C/Ctrl+F2 en la consola.
Al detenerse, se muestra un mensaje de confirmación.

Estructura del Código
Módulos utilizados:
time: Para manejar el intervalo de 5 segundos.
os: Para verificar la existencia del archivo texto.txt.
threading: Para ejecutar la función de copia de seguridad en un hilo separado.
Funciones principales:
1. backup_file(): Realiza la copia de seguridad en un bucle infinito.
2. main(): Inicia el programa y gestiona la ejecución del hilo de respaldo.
Uso
• El usuario crea o modifica el archivo texto.txt.
• El programa detecta los cambios y actualiza backup.txt cada 5 segundos.
• Se puede detener el programa en cualquier momento presionando Ctrl+C/Ctrl+F2.
Ventajas
1. Automatización: No requiere intervención del usuario para realizar copias de seguridad.
2. Simplicidad: El código es fácil de entender y modificar.
3. Eficiencia: El uso de hilos permite que el programa funcione en segundo plano sin
bloquear la ejecución principal.

Limitaciones
1. Intervalo fijo: El intervalo de 5 segundos no es configurable dinámicamente.
2. Dependencia del sistema: El programa debe ejecutarse en un entorno donde Python
esté disponible.

tests