import time
from gpiozero import DigitalInputDevice

# Configuración de los pines GPIO (Modo BCM)
# BCM 17 y 27 corresponden a los pines físicos 11 y 13 (Fases A1 y B1).
canal_A = DigitalInputDevice(17, pull_up=False)
canal_B = DigitalInputDevice(27, pull_up=False)

# Variables globales
g_step_count = 0
# Asegurate de que 200 sea el valor real del datasheet de tu encoder [cite: 123]
PPR = 200 
dt = 0.1

def mantener_interrupcion_A():
    """ ISR ultra rápida para el Canal A """
    global g_step_count
    if canal_B.is_active:
        g_step_count -= 1
    else:
        g_step_count += 1

def mantener_interrupcion_B():
    """ ISR ultra rápida para el Canal B """
    global g_step_count
    if canal_A.is_active:
        g_step_count += 1
    else:
        g_step_count -= 1

# Asignación de los callbacks
canal_A.when_activated = mantener_interrupcion_A
canal_B.when_activated = mantener_interrupcion_B

print("Sistema de lectura por interrupciones iniciado.")
print("Monitoreando flancos de subida...")
print("Presiona Ctrl+C para salir.\n")

try:
    pulsos_anteriores = 0
    
    # Reemplazamos pause() por nuestro propio lazo temporizado
    while True:
        # Frena la ejecución de ESTE bucle por dt segundos, 
        # pero las interrupciones siguen corriendo de fondo sin problemas.
        time.sleep(dt)
        
        # 1. Hacemos una copia local rápida para que la interrupción 
        # no nos cambie el número en el medio del cálculo
        pulsos_actuales = g_step_count
        
        # 2. Calculamos la variación en esta ventana de tiempo
        delta_pulsos = pulsos_actuales - pulsos_anteriores
        
        # 3. Matemática
        rpm = (delta_pulsos / PPR) * (60.0 / dt)
        anglecurr = (360.0 / PPR) * pulsos_actuales
        
        # 4. Mostramos resultados
        print(f"Posición: {pulsos_actuales} pasos | Ángulo: {anglecurr:.2f}° | Velocidad: {rpm:.2f} RPM")
        
        # 5. Actualizamos el registro para la próxima vuelta
        pulsos_anteriores = pulsos_actuales

except KeyboardInterrupt:
    print("\nMonitoreo finalizado.")

finally:
    # Limpieza y liberación de recursos
    canal_A.close()
    canal_B.close()
    print("Pines GPIO liberados correctamente.")