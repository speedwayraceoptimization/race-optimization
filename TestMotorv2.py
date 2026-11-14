#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
#  TestMotorv2.py
#  
#  Copyright 2026  <wfraspberrypi@raspberrypi>
#  
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#  
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#  
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software
#  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#  MA 02110-1301, USA.
#  
#  

from gpiozero import AngularServo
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

try:
	while True:
		print("Moving to 0 degrees")
		servo.angle = 0
		sleep(2)
		
		print("Moving to 90 degrees")
		servo.angle = 90
		sleep(2)
		
		print("Moving to 180 degrees")
		servo.angle = 180
		sleep(2)
		
except KeyboardInterrupt:
	#detach on Ctrl+C
	servo.detach()
	print("Program Stopped")
