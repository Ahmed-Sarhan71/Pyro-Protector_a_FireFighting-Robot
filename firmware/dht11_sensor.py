from config import DHT_PIN
import adafruit_dht
import board


_dht_device = None


def setup():
    global _dht_device
    try:
        pin_map = {
            2: board.D2,
            3: board.D3,
            4: board.D4,
            5: board.D5,
            6: board.D6,
            13: board.D13,
            17: board.D17,
            22: board.D22,
            23: board.D23,
            24: board.D24,
            25: board.D25,
            27: board.D27,
        }
        bcm_pin = pin_map.get(DHT_PIN)
        if bcm_pin is None:
            print(f"Unsupported DHT pin: {DHT_PIN}")
            _dht_device = None
            return
        _dht_device = adafruit_dht.DHT11(bcm_pin)
    except Exception as e:
        print(f"DHT11 init error: {e}")
        _dht_device = None


def read():
    if _dht_device is None:
        return None, None
    try:
        temp = _dht_device.temperature
        humidity = _dht_device.humidity
        return temp, humidity
    except RuntimeError:
        return None, None
    except Exception as e:
        print(f"DHT11 read error: {e}")
        return None, None
