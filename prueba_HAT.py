import lgpio
import time

# Pines encoder
A1 = 17
B1 = 27
A2 = 22
B2 = 23

# Pines salida
PWM_M1 = 12
PWM_M2 = 13
SD1 = 5
SD2 = 6

# Variables
enc1 = 0
enc2 = 0

last_A1 = 0
last_A2 = 0

duty = 50

# abrir gpio
h = lgpio.gpiochip_open(0)

# configurar entradas
lgpio.gpio_claim_input(h, A1)
lgpio.gpio_claim_input(h, B1)
lgpio.gpio_claim_input(h, A2)
lgpio.gpio_claim_input(h, B2)

# configurar salidas
lgpio.gpio_claim_output(h, PWM_M1)
lgpio.gpio_claim_output(h, PWM_M2)
lgpio.gpio_claim_output(h, SD1)
lgpio.gpio_claim_output(h, SD2)

# habilitar drivers
lgpio.gpio_write(h, SD1, 1)
lgpio.gpio_write(h, SD2, 1)

# PWM inicial
lgpio.tx_pwm(h, PWM_M1, 2000, duty)

print("Test HAT iniciado")

while True:

    A1_val = lgpio.gpio_read(h, A1)
    A2_val = lgpio.gpio_read(h, A2)

    # encoder 1
    if A1_val == 1 and last_A1 == 0:
        enc1 += 1

        duty += 5
        if duty > 90:
            duty = 10

        lgpio.tx_pwm(h, PWM_M1, 2000, duty)

    # encoder 2
    if A2_val == 1 and last_A2 == 0:
        enc2 += 1

        # pulso para M2
        lgpio.gpio_write(h, PWM_M2,1)
        time.sleep(0.001)
        lgpio.gpio_write(h, PWM_M2,0)

    last_A1 = A1_val
    last_A2 = A2_val

    print(
        "ENC1:",enc1,
        "ENC2:",enc2,
        "PWM duty:",duty,"%"
    )

    time.sleep(0.05)