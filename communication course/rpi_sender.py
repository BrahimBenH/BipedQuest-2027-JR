
import serial
import time

esp = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)

time.sleep(2)

def send_command(command, value):
    message = f"{command}:{value}\n"
    esp.write(message.encode())

send_command("F", 25)
time.sleep(5000)
send_command("R", 90)
