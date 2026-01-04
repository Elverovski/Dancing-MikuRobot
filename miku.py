import socket
import pigpio
import threading
import time
 
 
SERVO_AVANTBRAS_DROIT = 20
SERVO_BRAS_DROIT = 21
 
SERVO_AVANTBRAS_GAUCHE = 26
SERVO_BRAS_GAUCHE = 19
 
TETE = 13
 
PIR = 13
 
FREQ = 50
PORT = 3320
BUFFER_SIZE = 1024
 
stop_threads = False
 
 
def angle_to_duty_cycle(angle, servo):
    dc = angle / 180 * 10 + 2.5
    pi.set_PWM_dutycycle(servo,dc)
 
 
def mouvement_avantbras_droit():
    global stop_threads
    angle = 0
    count = 0
    while not stop_threads:
        angle_to_duty_cycle(angle, SERVO_AVANTBRAS_DROIT)
        if(count == 0):
            angle = 10
            count += 1
            time.sleep(1)
        elif(count == 1):
            angle = 170
            count += 1
            time.sleep(1)
        else:
            count = 0
            time.sleep(0.2)
 
def mouvement_avantbras_gauche():
    global stop_threads
    angle = 0
    count = 0
    while not stop_threads:
        angle_to_duty_cycle(angle, SERVO_AVANTBRAS_GAUCHE)
        if(count == 0):
            angle = 10
            count += 1
            time.sleep(1)
        elif(count == 1):
            angle = 170
            count += 1
            time.sleep(1)
        else:
            count = 0
            time.sleep(0.2)
 
 
def mouvement_bras_droit():
    global stop_threads
    angle = 0
    count = 0
    while not stop_threads:
        angle_to_duty_cycle(angle, SERVO_BRAS_DROIT)
 
        if(count == 0):
            angle = 10
            count += 1
            time.sleep(1)
        elif(count == 1):
            angle = 170
            count += 1
            time.sleep(1)
        else:
            count = 0
            time.sleep(0.2)
 
def mouvement_bras_gauche():
    global stop_threads
    angle = 0
    count = 0
    while not stop_threads:
        angle_to_duty_cycle(angle, SERVO_BRAS_GAUCHE)
        if(count == 0):
            angle = 10
            count += 1
            time.sleep(1)
        elif(count == 1):
            angle = 170
            count += 1
            time.sleep(1)
        else:
            count = 0
            time.sleep(0.2)
 
def mouvement_tete():
    global stop_threads
    angle = 0
    count = 0
    while not stop_threads:
        angle_to_duty_cycle(angle, TETE)
        if(count == 0):
            angle = 180
            count += 1
            time.sleep(1)
        elif(count == 1):
            angle = 10
            count += 1
            time.sleep(1)
        else:
            count = 0
            time.sleep(5)
       
 
def motion_function(gpio, edge, tick):
    global stop_threads
    print(stop_threads)
    print("Mouvement Detected")
   
    stop_threads = True
 
    if thread_one and thread_one.is_alive():
        thread_one.join()
   
   
 
 
try:
    pi = pigpio.pi()
    pi.set_mode(PIR,pigpio.INPUT)
 
    pi.set_mode(SERVO_AVANTBRAS_GAUCHE,pigpio.OUTPUT)
    pi.set_PWM_frequency(SERVO_AVANTBRAS_GAUCHE,FREQ)
    pi.set_PWM_range(SERVO_AVANTBRAS_GAUCHE,100)
 
    pi.set_mode(SERVO_AVANTBRAS_DROIT,pigpio.OUTPUT)
    pi.set_PWM_frequency(SERVO_AVANTBRAS_DROIT,FREQ)
    pi.set_PWM_range(SERVO_AVANTBRAS_DROIT,100)
 
    pi.set_mode(SERVO_BRAS_DROIT,pigpio.OUTPUT)
    pi.set_PWM_frequency(SERVO_BRAS_DROIT,FREQ)
    pi.set_PWM_range(SERVO_BRAS_DROIT,100)
 
    pi.set_mode(SERVO_BRAS_GAUCHE,pigpio.OUTPUT)
    pi.set_PWM_frequency(SERVO_BRAS_GAUCHE,FREQ)
    pi.set_PWM_range(SERVO_BRAS_GAUCHE,100)
 
    stop_threads = False
 
    socket_local = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    adr_local = ('', PORT)
 
    socket_local.bind(adr_local)
 
    print(f"On attend les instructions entrants au port {PORT}...")
   
    while True:
        buffer, adr_dist = socket_local.recvfrom(BUFFER_SIZE)
        message = buffer.decode().strip()
        print(message)
 
        if message == "start":
            thread_one = threading.Thread(target=mouvement_avantbras_gauche)
            thread_two = threading.Thread(target=mouvement_avantbras_droit)
            thread_tree = threading.Thread(target=mouvement_bras_gauche)
            thread_four = threading.Thread(target=mouvement_bras_droit)
            thread_five = threading.Thread(target=mouvement_tete)
 
            thread_one.start()
            thread_two.start()
            thread_tree.start()
            thread_four.start()
            thread_five.start()
 
            pi.callback(PIR, pigpio.EITHER_EDGE, motion_function)
 
        if stop_threads == True:
            break
 
except KeyboardInterrupt:
    print("Arrêt du programme")
    pi.set_PWM_dutycycle(SERVO_AVANTBRAS_GAUCHE,2.5)
    pi.set_PWM_dutycycle(SERVO_AVANTBRAS_DROIT,2.5)
    pi.set_PWM_dutycycle(SERVO_BRAS_DROIT,2.5)
    pi.set_PWM_dutycycle(SERVO_BRAS_GAUCHE,2.5)
    pi.stop()