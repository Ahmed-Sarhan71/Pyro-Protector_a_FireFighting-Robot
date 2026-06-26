import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

# --- Motor driver L298N ---
IN1 = 23
IN2 = 24
IN3 = 25
IN4 = 8

MOTOR_PINS = [IN1, IN2, IN3, IN4]

# --- Obstacle ultrasonic HC-SR04 ---
OBSTACLE_TRIG = 17
OBSTACLE_ECHO = 4

# --- Water level ultrasonic HC-SR04 ---
WATER_TRIG = 27
WATER_ECHO = 22

# --- Servo for sensor scanning ---
SERVO_PIN = 10

# --- Flame sensors (digital, binary output) ---
FLAME_FRONT = 5
FLAME_LEFT = 6
FLAME_RIGHT = 13
FLAME_BACK = 19

FLAME_PINS = [FLAME_FRONT, FLAME_LEFT, FLAME_RIGHT, FLAME_BACK]

# --- Water pump relay ---
RELAY_PIN = 21

# --- DHT11 temperature/humidity ---
DHT_PIN = 2

# --- Behaviour constants ---
OBSTACLE_THRESHOLD_CM = 20
SERVO_CENTER = 7.5
SERVO_LEFT = 2.5
SERVO_RIGHT = 12.5
SERVO_FREQ = 50

THINGSPEAK_INTERVAL_S = 16
MAIN_LOOP_DELAY_S = 0.05
