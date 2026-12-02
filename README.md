# Project D

## _Group 22_

## Description

Our project is to design and build an automated ball-sorting system using a delta robot. Balls will enter the system through a predefined inlet pipe and land on a conveyor belt, which transports them to a designated tray within the delta robot's working area. The delta robot will pick up the balls individually using a vacuum suction cup attached to the arm of the delta robot and place them into a predefined outlet pipe.

We are using a Raspberry Pi 4B as the main computer, connected to a camera that monitors the tray and detects the positions of the balls using computer vision. The detected positions will be be converted from camera coordinates into the robot's coordinate system. The robot's movement will be controlled using inverse kinematics and three stepper motors. For gripping the balls, we use a 12 V vacuum pump connected to a silicone suction cup. This will allow the robot to pick up and release the balls when needed. The tube runs to the end effector in the center of delta robots arms so it does not get in the way of the movement. All cables that are needed at the top of the robot, will move there attached to the support leg.

## Schedule

**W14** Proof of concept (Demo video, Code, Challenges & solutions)

**W15** Proof of concept (Optimisation, solving suction cup attaching problems)

## How to assemble

[Assembly guide](/ASSEMBLY_GUIDE.md)

[How to run](/HOW_TO_RUN.md)

## Current problems

* Attaching suction cup to the tube. (One option is to design a 3D printed adapter that uses M5 heat-inserts to attach suction cup and tubing)

* Steppers are heating up, softening biceps and making them loose. Can be tightened easily, but is not ideal. (Had the idea to use heatsinks)

* Camera stopping conveyor after the ball is settled, meaning other balls keep flowing to scatter plate. (Software fixes in progress)

* Balls fall through conveyor end. (Fixed by printing a scatter plate. In progress)

## Project members
* Marko Pohlak
* Aston Parol
* Markus Leppoja
* Thor Härm

