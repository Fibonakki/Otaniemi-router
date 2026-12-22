# Otaniemi-router

All rights reserved.

Otaniemi router is a router program designed to calculate the 1. fastest and 2. shortest routes for the user within the Otaniemi area in Espoo Finland.  Before route calculation, the user picks their preferred road types that should be included in the calculation - either heavy/light/both. The user then clicks on their destinated start and end points, after which the program automatically calculates the most optimal route and flashes it to the user.

The user may also input north and east coordinates for their destinated start and end points. After that, the user starts the calculation by pressing 'Run the programme' button. For all route selections, the program presents the total length of the route for the user in the lower left corner of the app window. 

The program  calculates the fastest route via allowed road types by using the Dijkstra-algorithm. For the shortest route, the program uses the total calculated distance as the weight.

# Running the program


Using PyCharm (Recommended)

1. Open the project folder in PyCharm.
2. Configure a Python interpreter if prompted.
3. Navigate to code/GUI.py and click the green Run button.

Using the Terminal

1. Open your terminal and navigate to the code directory inside the project folder:
bash
cd path/to/project-folder/code

3. Run the application:
bash
python GUI.py

(Note: Depending on your system configuration, you may need to use python3 instead of python.)

# Example of the program running

![example](Nytttallennus2026-12-22002706-ezgif.com-video-to-gif-converter.gif)

# My improvement suggestions

Bcause this project was an university coursework, the aim was to create a robust Python routing engine with a functional GUI. Some ideas of how I could improve the implementation of this program are:

1. scalable app window (vital for a program meant to use on a smartphone)
2. background map (easier for all users to view the area and the calculated route)
3. zoomable and rotatable map
