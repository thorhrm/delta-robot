# Project D

## _Group 22_

## Description

Our project is to design and build an automated ball-sorting system using a delta robot. Balls will enter the system through a predefined inlet pipe and land on a conveyor belt, which transports them to a designated tray within the delta robot's working area. The delta robot will pick up the balls individually using a vacuum suction cup attached to the arm of the delta robot and place them into a predefined outlet pipe.

We plan to use a Raspberry Pi as the main computer, connected to a camera that monitors the tray and detects the positions of the balls using computer vision. The detected positions will be be converted from camera coordinates into the robot's coordinate system. The robot's movement will be controlled using inverse kinematics and three stepper motors. For gripping the balls, we plan to use a small 12 V vacuum pump connected to a silicone suction cup through a solenoid valve. This will allow the robot to pick up and release the balls when needed. The tube will run to the end effector in the center of delta robots arm so it does not get in the way of the movement. All cables that are needed at the top of the robot, will move there attached to the support leg. To make sure the stepper motors know their location after turning on, we will be using micro switches to home the motors.

The project will involve designing, 3D-printing and assembling the mechanical structure of the delta robot and the conveyor belt, implementing the control software using Python, integrating the camera and vacuum system and testing the sorting process. The end goal would be to create a system that can autonomously detect, pick up and transfer balls from the conveyor belt to the outlet pipe.

## Components list

| Item | Link to the item | Quantity by students | Quantity by instructors | Production method | Total |
| ---- | ---------------- | --------------: | --------------------: | -------: | :---: |
| Stepper motor SM-42BYG011-25 | from hardware list | 0 | 3 | N/A | 3 |
| A4988 stepper driver | from hardware list | 0 | 3 | N/A | 3 |
| Electrolytic capacitor 100 µF | https://www.oomipood.ee/en/product/100_25pht_100uf_25v_105c_6_11mm | 0 | 3 | N/A | 3 |
| Snap switch | https://www.lemona.ee/en/snap-switch-on-on-nonfixed-3pins-5a-250vac-spdt-20x17-5x6-4mm-soldered-connectors-with-lever-highly.html | 0 | 3 | N/A | 3 |
| Logitech C170 webcam | from hardware list | 0 | 1 | N/A | 1 |
| RaspberryPi 3B+ | from hardware list | 0 | 1 | N/A | 1 |
| SD-card | from hardware list | 0 | 1 | N/A | 1 |
| SD-card adapter | from hardware list | 0 | 1 | N/A | 1 |
| 12V Power supply | https://www.oomipood.ee/en/product/lrs_150_12_toiteplokk_12vdc_12_5a_150w_ip20_mean_well | 0 | 1 | N/A | 1 |
| Power cable | https://www.oomipood.ee/en/product/cegl11918bk_230vac_toitejuhe_h05vv_f_3g0_75_1_5m_must_neopreen | 0 | 1 | N/A | 1 |
| Step-down converter | https://www.oomipood.ee/en/product/toitemoodul_dcdc_cvcc_stepdown_532v12730v_5a_led | 0 | 1 | N/A | 1 |
| Continuous servo with servo arms | from hardware list | 0 | 2 | N/A | 2 |
| Plywood for the conveyor wall |  | 0 | 600x300mm | Built in workshop | 600x300mm |
| Conveyor segments |  | 0 | TBA | 3D printing | TBA |
| Vacuum pump | from hardware list | 0 | 1 | N/A | 1 |
| Solenoid valve | from hardware list | 0 | 1 | N/A | 1 |
| Vacuum filter | https://fipa.com/en-EE/variant/71-000 | 0 | 1 | N/A | 1
| Suction Cup | https://www.lemona.ee/industrial-robotics-smz-10-01-06-02998.html | 0 | 1 | N/A | 1
| Pneumatic tubing | https://hpcontrol.ee/przewod-waz-pneumatyczny-poliuretanowy-pu-4-2-5-mm-1mb-niebieski.html | 0 | 5 meters | N/A | 5 meters
| Pneumatic connectors | | 0 | 1 | N/A | 1 |
| MOSFET | from hardware list | 0| 2 | N/A | 2 |
| MOSFET driver | from hardware list | 0 | 1 | N/A | 1 |
| Jumper Wires | from hardware list | 0 | kit of different sizes | N/A | kit of different sizes |
| Solid core breadboard wires | from hardware list | 0 | kit of different sizes | N/A | kit of different sizes |
| Diodes | from lab | 0 | 4 | N/A | 4 |
| Breadboard 400 point | from hardware list | 0 | 2 | N/A | 2 |
| Breadboard 830 point | from hardware list | 0 | 1 | N/A | 1 |
| Delta arm base, biceps, forearms, joints, end effector | custom design | smaller prototype parts | final design | 3D printing | final design parts |
| Male-Female pinheaders | | 0 | ~30 | N/A | ~30 |
| Prototype board | https://www.oomipood.ee/product/makettplaat_90150mm_eraldi | 0 | 2 | N/A | 2 |
| Micro USB (Male) - USB A (Male) |  | 0 | 1 | N/A | 1 |
| HDMI cable | | 0 | 1 | N/A | 1 |
| Paperclips | | 0 | ~100 | N/A | ~100 |
| X-aluminium profile | | 0 | 2.5m | N/A | 2.5m |

## Schedule

**W10** Project plan in git, prototyping

**W11** Electronics scheme and material gathering, prototyping

**W12** Connected eletronics and first code, 3d printed parts assembly

**W13** Robot ready for movement and a code to control it, demo video ready

**W14** Proof of concept (Demo video, Code, Challenges & solutions)

## Visuals

### Side view

![Side view](./visuals/g22_project_sketch_side_v2.png)

### Top view

![Top view](./visuals/g22_project_sketch_top_v2.png)

### Angle view

![Angle view](./visuals/g22_project_sketch_angle_v2.png)

## Project members
<<<<<<< HEAD
<<<<<<< HEAD
* Marko Pohlak
* Aston Parol
* Markus Leppoja
* Thor Härm
=======

* Marko Pohlak
* Aston Parol
* Markus Leppoja
* Thor Härm
>>>>>>> master
