import time
import board
import adafruit_dht
dht = adafruit_dht.DHT11(board.D4, use_pulseio=False) #D4 is BCM mode
while True:
    
    temp = dht.temperature
    humid = dht.humidity
    print(f"Temp: {temp:.1f}C Humidity: {humid:.1f}%")
    time.sleep(2)