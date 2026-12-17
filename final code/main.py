import serial
import time
from detection import get_aruco_id


esp = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)


time.sleep(2)
def send_command(command, value):
   message = f"{command}:{value}\n"
   esp.write(message.encode())






send_command("C", 20)
time.sleep(1)
aruco_id1 = get_aruco_id(timeout=10.0, show_window=True)
time.sleep(2)
send_command("C", 160)
time.sleep(1)
aruco_id2 = get_aruco_id(timeout=10.0, show_window=True)
time.sleep(2)
if aruco_id1 > aruco_id2:
   send_command("R",0)
   send_command("F",50)


else:
   send_command("R",180)
