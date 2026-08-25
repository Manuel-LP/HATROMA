import time
from gpiozero import DigitalInputDevice
from signal import pause

# Configuración de los pines GPIO (Modo BCM)
# Forzamos pull_down=True para que el estado de reposo sea GND (0v)
# active_high=True hace que 'when_activated' responda al flanco de subida (0 -> 1)
canal_A = DigitalInputDevice(11, pull_up=False)
canal_B = DigitalInputDevice(13, pull_up=False)

# Variable global para contar los pasos (equivalente a gStepCount)
g_step_count = 0
pulsos_anteriores = 0
PPR = 200
dt = 0.1
def mantener_interrupcion_A():
    """ ISR para el Canal A (Flanco de subida) """
    global g_step_count
    global pulsos_anteriores
    global PPR
    global dt
    # Si ocurre un flanco de subida en A, leemos el estado instantáneo de B
    # Equivalente a: (P1IN & CHB) ? gStepCount-- : gStepCount++;
    if canal_B.is_active:
        g_step_count -= 1
    else:
        g_step_count += 1
    
    pulsos_actuales = g_step_count
    delta_pulsos = pulsos_actuales - pulsos_anteriores
    rpm = (delta_pulsos / PPR) * (60.0 / dt)
    pulsos_anteriores = pulsos_actuales

    anglecurr = 360 / PPR * g_step_count
    print(f"Posición actual: {g_step_count} pasos")
    print(f"Ángulo actual: {anglecurr:.2f} grados")
    print(f"Velocidad: {rpm:.2f} RPM")

def mantener_interrupcion_B():
    """ ISR para el Canal B (Flanco de subida) """
    global g_step_count
    global pulsos_anteriores
    global PPR
    global dt
    # Si ocurre un flanco de subida en B, leemos el estado instantáneo de A
    # Equivalente a: (P1IN & CHA) ? gStepCount++ : gStepCount--;
    if canal_A.is_active:
        g_step_count += 1
    else:
        g_step_count -= 1
    
    pulsos_actuales = g_step_count
    delta_pulsos = pulsos_actuales - pulsos_anteriores
    rpm = (delta_pulsos / PPR) * (60.0 / dt)
    pulsos_anteriores = pulsos_actuales

    anglecurr = 360 / PPR * g_step_count
    print(f"Posición actual: {g_step_count} pasos")
    print(f"Ángulo actual: {anglecurr:.2f} grados")
    print(f"Velocidad: {rpm:.2f} RPM")


# Asignación de los callbacks (enlaces a las funciones de interrupción)
canal_A.when_activated = mantener_interrupcion_A
canal_B.when_activated = mantener_interrupcion_B


print("Sistema de lectura por interrupciones iniciado.")
print("Monitoreando flancos de subida en GPIO 24 y 25...")
print("Presiona Ctrl+C para salir.")

try:
    # pause() mantiene el script vivo en un hilo de ejecución secundario
    # esperando los eventos de hardware sin consumir CPU.
    pause()

except KeyboardInterrupt:
    print("\nMonitoreo finalizado.")

finally:
    # Limpieza y liberación de recursos
    canal_A.close()
    canal_B.close()
    print("Pines GPIO liberados correctamente.")