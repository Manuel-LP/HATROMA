import RPi.GPIO as GPIO
import time

# Usar la numeración BCM del procesador
GPIO.setmode(GPIO.BCM)

PIN_SALIDA_1 = 17
PIN_SALIDA_2 = 18
GPIO.setup(PIN_SALIDA_1, GPIO.OUT)
GPIO.setup(PIN_SALIDA_2, GPIO.OUT)

print("Generando onda cuadrada en GPIO 17 y 18... Presiona Ctrl+C para detener.")

try:
    # while True:
        GPIO.output(PIN_SALIDA_1, GPIO.HIGH)
        time.sleep(0.25)  # Tiempo en ALTO
        GPIO.output(PIN_SALIDA_2, GPIO.HIGH)

        time.sleep(0.25)
        GPIO.output(PIN_SALIDA_1, GPIO.LOW)
        time.sleep(0.25)  # Tiempo en BAJO
        GPIO.output(PIN_SALIDA_2, GPIO.LOW)
        print("\nLimpiando pines GPIO...")
        GPIO.cleanup()
except KeyboardInterrupt:
    # Esto apaga el pin y libera los recursos cuando cortas el programa
    print("\nLimpiando pines GPIO...")
    GPIO.cleanup()