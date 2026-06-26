import RPi.GPIO as GPIO
import time

import config
import motors
import ultrasonic
import servo_scan
import flame_sensor
import water_pump
import dht11_sensor
import thingspeak


FIRE_EXTINGUISH_CHECK_INTERVAL = 0.5


def avoid_obstacle():
    motors.stop()
    time.sleep(0.2)

    servo_scan.set_angle(config.SERVO_LEFT)
    time.sleep(0.3)
    dist_left = ultrasonic.get_distance(config.OBSTACLE_TRIG, config.OBSTACLE_ECHO)

    servo_scan.set_angle(config.SERVO_RIGHT)
    time.sleep(0.3)
    dist_right = ultrasonic.get_distance(config.OBSTACLE_TRIG, config.OBSTACLE_ECHO)

    servo_scan.set_angle(config.SERVO_CENTER)
    time.sleep(0.2)

    print(f"Obstacle — L:{dist_left}cm  R:{dist_right}cm")

    if dist_left < 0 and dist_right < 0:
        motors.move_backward()
        time.sleep(0.5)
        motors.turn_left()
        time.sleep(0.4)
    elif dist_left >= dist_right:
        motors.turn_left()
        time.sleep(0.4)
    else:
        motors.turn_right()
        time.sleep(0.4)

    motors.stop()
    time.sleep(0.2)


def handle_fire():
    print("FIRE DETECTED!")
    motors.stop()
    water_pump.pump_on()

    while flame_sensor.fire_detected():
        time.sleep(FIRE_EXTINGUISH_CHECK_INTERVAL)

    water_pump.pump_off()
    print("Fire extinguished, resuming roam")


def main():
    ultrasonic.setup(config.OBSTACLE_TRIG, config.OBSTACLE_ECHO)
    ultrasonic.setup(config.WATER_TRIG, config.WATER_ECHO)
    motors.setup()
    servo_scan.setup()
    flame_sensor.setup()
    water_pump.setup()
    dht11_sensor.setup()

    last_thingspeak = 0

    print("Pyro Protector starting...")

    try:
        while True:
            now = time.time()

            if flame_sensor.fire_detected():
                handle_fire()
                last_thingspeak = 0
                continue

            distance = ultrasonic.get_distance(config.OBSTACLE_TRIG, config.OBSTACLE_ECHO)
            print(f"Distance: {distance}cm")

            if distance < 0:
                motors.stop()
            elif distance > config.OBSTACLE_THRESHOLD_CM:
                motors.move_forward()
            else:
                avoid_obstacle()

            if now - last_thingspeak >= config.THINGSPEAK_INTERVAL_S:
                temp, humidity = dht11_sensor.read()
                water_level = ultrasonic.get_distance(config.WATER_TRIG, config.WATER_ECHO)
                flame = flame_sensor.fire_detected()
                print(f"ThingSpeak — T:{temp} H:{humidity} W:{water_level} F:{flame}")
                thingspeak.send(temp, humidity, flame, water_level)
                last_thingspeak = now

            time.sleep(config.MAIN_LOOP_DELAY_S)

    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        motors.stop()
        water_pump.pump_off()
        servo_scan.cleanup()
        GPIO.cleanup()
        print("Cleanup done")


if __name__ == "__main__":
    main()
