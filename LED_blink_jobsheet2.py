import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM) # set numbering mode
GPIO.setup(22,GPIO.OUT)# set pin as a input or output
GPIO.setup(17,GPIO.OUT)# set pin as a input or output
GPIO.setup(27,GPIO.OUT)# set pin as a input or output
count = 0

while True:
    count += 1
    GPIO.output(22,GPIO.HIGH) # Turn on led
    GPIO.output(17,GPIO.HIGH)
    GPIO.output(27,GPIO.HIGH)
    print(f"led on {count}")
    time.sleep(0.5)
    
    GPIO.output(22,GPIO.LOW) #Turn off led
    GPIO.output(17,GPIO.LOW)
    GPIO.output(27,GPIO.LOW)
    print("led off")
    
    
    
    