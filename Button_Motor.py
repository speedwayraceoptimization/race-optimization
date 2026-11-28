from gpiozero import AngularServo, Button
from gpiozero.pins.pigpio import PiGPIOFactory
from time import sleep

factory = PiGPIOFactory()

servo = AngularServo(
	18,
	min_angle=0,
	max_angle=180,
	min_pulse_width=0.5/1000,
	max_pulse_width=2.5/1000,
	pin_factory=factory
)

clockwise_button = Button(17, pull_up=True)
counterclockwise_button = Button(27, pull_up=True)

angle = 0
servo.angle = angle

print("Servo starts at 0 degrees")
print("Pushbutton to turn motor in positive direction") #for real project i'd like to have a motor that can spin infinitely in both directions. controlled by two buttons for cw and ccw

while True:
	
	if clockwise_button.is_pressed:
		angle = min(180, angle + 1)
		servo.angle = angle
		print(f"Angle = {angle}")
		
	elif counterclockwise_button.is_pressed:
		angle = max(0, angle - 1)
		servo.angle = angle
		print(f"Angle = {angle}")
		
	sleep(0.02)
