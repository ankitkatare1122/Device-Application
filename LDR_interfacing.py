import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)# set numbering mode
LDR = 26
LED = 27
Buzzer = 22

GPIO.setup(Buzzer,GPIO.OUT)
GPIO.setup(LED,GPIO.OUT)
GPIO.setup(LDR,GPIO.IN)

while True:
    LDR_Status = GPIO.input(26)
    
    if (LDR_Status == 1):
        GPIO.output(Buzzer,GPIO.HIGH)
        GPIO.output(LED,GPIO.HIGH)
        print("LED ON")
        time.sleep(0.5)
        GPIO.output(Buzzer,GPIO.LOW)
        GPIO.output(LED,GPIO.LOW)
        print("LED OFF")
        time.sleep(0.5)