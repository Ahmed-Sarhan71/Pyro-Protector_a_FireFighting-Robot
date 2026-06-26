import RPi.GPIO as GPIO
from config import RELAY_PIN


def setup():
    GPIO.setup(RELAY_PIN, GPIO.OUT)
    GPIO.output(RELAY_PIN, GPIO.LOW)


def pump_on():
    GPIO.output(RELAY_PIN, GPIO.HIGH)


def pump_off():
    GPIO.output(RELAY_PIN, GPIO.LOW)
