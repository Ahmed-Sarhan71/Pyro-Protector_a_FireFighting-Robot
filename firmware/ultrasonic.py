import RPi.GPIO as GPIO
import time


def setup(trig_pin, echo_pin):
    GPIO.setup(trig_pin, GPIO.OUT)
    GPIO.setup(echo_pin, GPIO.IN)
    GPIO.output(trig_pin, False)
    time.sleep(0.1)


def get_distance(trig_pin, echo_pin, timeout=0.1):
    GPIO.output(trig_pin, True)
    time.sleep(0.00001)
    GPIO.output(trig_pin, False)

    pulse_start = time.time()
    pulse_end = time.time()

    timeout_start = time.time()
    while GPIO.input(echo_pin) == 0:
        pulse_start = time.time()
        if time.time() - timeout_start > timeout:
            return -1

    while GPIO.input(echo_pin) == 1:
        pulse_end = time.time()
        if time.time() - pulse_start > timeout:
            return -1

    elapsed = pulse_end - pulse_start
    distance = (elapsed * 34300) / 2
    return round(distance, 1)
