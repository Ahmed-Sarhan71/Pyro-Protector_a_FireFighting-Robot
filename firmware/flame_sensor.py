import RPi.GPIO as GPIO
from config import FLAME_PINS


def setup():
    for pin in FLAME_PINS:
        GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)


def fire_detected():
    for pin in FLAME_PINS:
        if GPIO.input(pin) == GPIO.HIGH:
            return True
    return False
