# Project D

## _Group 22_

## Description

Our project is to design and build an automated ball-sorting system using a delta robot. Balls will enter the system through a predefined inlet pipe and land on a conveyor belt, which transports them to a designated tray within the delta robot's working area. The delta robot will pick up the balls individually using a vacuum suction cup attached to the arm of the delta robot and place them into a predefined outlet pipe.

We plan to use a Raspberry Pi as the main computer, connected to a camera that monitors the tray and detects the positions of the balls using computer vision. The detected positions will be be converted from camera coordinates into the robot's coordinate system. The robot's movement will be controlled using inverse kinematics and three stepper motors. For gripping the balls, we plan to use a small 12 V vacuum pump connected to a silicone suction cup through a solenoid valve. This will allow the robot to pick up and release the balls when needed.

The project will involve designing, 3D-printing and assembling the mechanical structure of the delta robot and the conveyor belt, implementing the control software using Python, integrating the camera and vacuum system and testing the sorting process. The end goal would be to create a system that can autonomously detect, pick up and transfer balls from the conveyor belt to the outlet pipe.

## Components list

| Item | Link to the item | Quantity by students | Quantity by instructors | Production method | Total |
| ---- | ---------------- | --------------: | --------------------: | -------: | :---: |
| Stepper motor SM-42BYG011-25 |  | 0 | 3 | N/A | 3 |
| A4988 stepper driver |  | 0 | 3 | N/A | 3 |
| Electrolytic capacitor 100 µF |  | 0 | 3 | N/A | 3 |
| Snap switch | https://www.lemona.ee/en/snap-switch-on-on-nonfixed-3pins-5a-250vac-spdt-20x17-5x6-4mm-soldered-connectors-with-lever-highly.html | 0 | 3 | N/A | 3 |
| Logitech C170 webcam |  | 0 | 1 | N/A | 1 |
| RaspberryPi 3B+ |  | 0 | 1 | N/A | 1 |
| SD-card |  | 0 | 1 | N/A | 1 |
| SD-card adapter |  | 0 | 1 | N/A | 1 |
| 12V Power supply at least 8A to be safe | https://www.oomipood.ee/en/product/lrs_150_12_toiteplokk_12vdc_12_5a_150w_ip20_mean_well | 0 | 1 | N/A | 1 |
| Power cable | https://www.oomipood.ee/en/product/cegl11918bk_230vac_toitejuhe_h05vv_f_3g0_75_1_5m_must_neopreen | 0 | 1 | N/A | 1 |
| Step-down converter | https://www.oomipood.ee/en/product/toitemoodul_dcdc_cvcc_stepdown_532v12730v_5a_led | 0 | 1 | N/A | 1 |
| Continuous servo with servo arms |  | 0 | 2 | N/A | 2 |
| Plywood for the conveyor wall |  | 0 | 600x300mm | Built in workshop | 600x300mm |
| Conveyor segments |  | 0 | TBA | 3D printing | TBA |
| Vacuum pump | | 0 | 1 | N/A | 1 |
| Solenoid valve | | 0 | 1 | N/A | 1 |
| Vacuum filter | https://www.lemona.ee/industrial-robotics-smz-10-01-06-02998.html | 0 | 1 | N/A | 1
| Suction Cup | https://www.lemona.ee/industrial-robotics-smz-10-01-06-02998.html | 0 | 1 | N/A | 1
| Pneumatic tubing | https://hpcontrol.ee/przewod-waz-pneumatyczny-poliuretanowy-pu-4-2-5-mm-1mb-niebieski.html | 0 | 5 meters | N/A | 5 meters
| Pneumatic connectors | | 0 | 1 | N/A | 1 |
| MOSFET | | 0| 2 | N/A | 2 |
| MOSFET driver | | 0 | 1 | N/A | 1 |
| Jumper Wires | | 0 | N/A | N/A | N/A |
| Diodes| | 0 | 4 | N/A | 4 |

**CONVEYER & WIRES NEEDS TO BE ADDED**

## Components list

| Item | Link to the item | Quantity by students | Quantity by instructors | Production method | Total |
| ---- | ---------------- | --------------: | --------------------: | -------: | :---: |
| Stepper motor SM-42BYG011-25 |  | 0 | 3 | N/A | 3 |
| A4988 stepper driver |  | 0 | 3 | N/A | 3 |
| Electrolytic capacitor 100 µF |  | 0 | 3 | N/A | 3 |
| Snap switch | https://www.lemona.ee/en/snap-switch-on-on-nonfixed-3pins-5a-250vac-spdt-20x17-5x6-4mm-soldered-connectors-with-lever-highly.html | 0 | 3 | N/A | 3 |
| Logitech C170 webcam |  | 0 | 1 | N/A | 1 |
| RaspberryPi 3B+ |  | 0 | 1 | N/A | 1 |
| SD-card |  | 0 | 1 | N/A | 1 |
| SD-card adapter |  | 0 | 1 | N/A | 1 |
| 12V Power supply at least 8A to be safe | https://www.oomipood.ee/en/product/lrs_150_12_toiteplokk_12vdc_12_5a_150w_ip20_mean_well | 0 | 1 | N/A | 1 |
| Power cable | https://www.oomipood.ee/en/product/cegl11918bk_230vac_toitejuhe_h05vv_f_3g0_75_1_5m_must_neopreen | 0 | 1 | N/A | 1 |
| Step-down converter | https://www.oomipood.ee/en/product/toitemoodul_dcdc_cvcc_stepdown_532v12730v_5a_led | 0 | 1 | N/A | 1 |
| Continuous servo with servo arms |  | 0 | 2 | N/A | 2 |
| Plywood for the conveyor wall |  | 0 | 600x300mm | Built in workshop | 600x300mm |
| Conveyor segments |  | 0 | TBA | 3D printing | TBA |
| Vacuum pump | | 0 | 1 | N/A | 1 |
| Solenoid valve | | 0 | 1 | N/A | 1 |
| Vacuum filter | https://www.lemona.ee/industrial-robotics-smz-10-01-06-02998.html | 0 | 1 | N/A | 1
| Suction Cup | https://www.lemona.ee/industrial-robotics-smz-10-01-06-02998.html | 0 | 1 | N/A | 1
| Pneumatic tubing | https://hpcontrol.ee/przewod-waz-pneumatyczny-poliuretanowy-pu-4-2-5-mm-1mb-niebieski.html | 0 | 5 meters | N/A | 5 meters
| Pneumatic connectors | | 0 | 1 | N/A | 1 |
| MOSFET | | 0| 2 | N/A | 2 |
| MOSFET driver | | 0 | 1 | N/A | 1 |
| Jumper Wires | | 0 | N/A | N/A | N/A |
| Diodes| | 0 | 4 | N/A | 4 |

**SUCTION CUP STUFF, CONVEYER, LCD?, WIRES NEEDS TO BE ADDED**

## Visuals

![Side view](./visuals/g22_project_sketch_side_v1.png)
![Down view](./visuals/g22_project_sketch_down_v1.png)

## TO-DO list

* You will need to add at least 3 sections to your project's README.md file:

Component list

Overview

Updated sketch

* Weekly update
<<<<<<< HEAD

=======
>>>>>>> ec5bfdf (new TO-DO)

### Common pitfalls

* Not adding the quantities for the items needed in the components list.
* Not considering the wiring and power requirements of your robot in the component list.
* You have to go shopping for the project on your own if you do not add a detailed component list for the course project.
* It is still possible that you need to get some of your own hardware. Not telling us might just make your list longer.
* Your commits are not visible on the main branch - this means that we do not count them for the deadline.
* Your Readme file does not render nicely on GitLab - check your syntax after pushing the changes to the document.
* The project overview section is mostly a copy from the proposed topics section. You need to explain the project in your own words.
* You create a merge conflict and force a solution such that there will be a lot of no-use characters in your final version.
* When you get a merge conflict, take time to resolve it. Reading through the output that git gives you is a good starting point.
* The top and side view in the updated sketch mix elements from various views.

## Project members

* Marko Pohlak
* Aston Parol
* Markus Leppoja
* Thor Härm
