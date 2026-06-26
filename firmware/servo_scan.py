import RPi.GPIO as GPIO
from config import SERVO_PIN, SERVO_FREQ, SERVO_CENTER, SERVO_LEFT, SERVO_RIGHT


_servo = None


def setup():
    global _servo
    GPIO.setup(SERVO_PIN, GPIO.OUT)
    _servo = GPIO.PWM(SERVO_PIN, SERVO_FREQ)
    _servo.start(SERVO_CENTER)


def set_angle(duty):
    _servo.ChangeDutyCycle(duty)


def cleanup():
    if _servo:
        _servo.stop()
