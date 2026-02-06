"""
This is a catch all program designed for the following:
- Plotting (Bode Plot, Root Locus, etc.)
- Capturing Transfer Function for Inverted Pendulum System
"""

'Imports'
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import control as ct
import control.matlab as ml
import math as m


###'Parameters'###
'Mass of Pendulum (mr) and Cart (mc). Kept as 1 and 2, respectively for now'
mr = 10.318/1000 #Mass in Kg
mc = 412.058/1000 #Mass in Kg

l = 100/1000 #Mass in m

g = 9.8 # gravitation according to gravity
b1 = .5 #equivalent to lower case b. This value needs to change
b2 = .5 #equivalent to upper case B. This value needs to change


##Controls Parameters
#k_pot = 1/m.pi;
#kp=-70
#ki= 10
#kd=100


'Transfer Function: The following lower case letters are to simplify the coding process'
s = ct.tf('s')

d = (s**2 * (mc+mr)) + (s*b1)
e = (s**2) * (mr*l)
f = (s**2)* (mr*l)
g = ((s**2)*(mr*l**2)) + (s*b2) + (mr*g*l)

tf_sys = (f/d)/(((e*f)/d) -g) #System Transfer Function

'PID Loop TF'
'pid_H = kp + (ki/ct.tf('')) + (kd*ct.tf(''))'
'print(pid_H)'
'Closed Loop Transfer Function Given H and Sensor Coefficient K_pot'

'H_new = H * pid_H'


plt.figure(1)
mag,phase,freq = ml.bode(tf_sys)
print(tf_sys)

plt.figure(2)
t, step = ct.step_response(tf_sys)
plt.plot(t, step)

plt.figure(3)
x_lim = (-1,5)
y_lim = (-1,1)
roots, gain = ct.root_locus(tf_sys, xlim = x_lim, ylim = y_lim, plot = True)
pole_tf = ml.poles(tf_sys)
zeros_tf = ct.zeros(tf_sys)
print(pole_tf)

plt.show()
'''
cltf = (H)/(1+(k_pot*H))
t, step = ct.step_response(cltf)
print(cltf)

plt.figure(1)
mag, phase, freq = ml.bode(cltf)
H_ss = ct.tf2ss(H)
print(H_ss)
plt.figure(2)
time, response = ct.step_response(cltf)
plt.plot(time, response)

plt.figure(3)
plt.plot(t, step)

pole_tf = ml.poles(cltf)
zeros_tf = ct.zeros(cltf)
print(pole_tf)

x_lim = (-1,5)
y_lim = (-1,1)
roots, gain = ct.root_locus(cltf, xlim = x_lim, ylim = y_lim, plot = True)
plt.show()'''


