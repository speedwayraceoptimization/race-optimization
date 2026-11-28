from gpiozero import AngularServo, RotaryEncoder, Button
from gpiozero.pins.pigpio import PiGPIOFactory
from signal import pause

factory = PiGPIOFactory()

servo = AngularServo(
	18, 
	min_angle=0,
	max_angle=180,
	min_pulse_width=0.5/1000,
	max_pulse_width=2.5/1000,
	pin_factory=factory
)

encoder = RotaryEncoder(
	a=17,
	b=27,
	wrap=False
)

button = Button(22, pull_up=False)

angle = 90
servo.angle = angle

print("Servo centered at 90 degrees")
print("Rotate encoder to control motor")
print("Press encoder button to return to center (90 degrees)")

def clockwise():
	
	global angle
	
	angle = min(180, angle + 2)
	servo.angle = angle
	
	print(f"Angle = {angle}")
	
def counter_clockwise():
	
	global angle
	
	angle = max(0, angle - 2)
	servo.angle = angle
	
	print(f"Angle = {angle}")
	
def center_servo():
	
	global angle
	
	angle = 90
	servo.angle = angle
	
	print(f"Centered at 90. True value = {angle}")
	
encoder.when_rotated_clockwise = clockwise
encoder.when_rotated_counter_clockwise = counter_clockwise

pause()
