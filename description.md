# Purpose - Visualisate my idea with tkinter

## Make Class for calculation objects

* Graph was created in file Structure.py

## Make Tkinter Window and Canvas widjet for visualisation of idea

* Task completed and result is file GUI.py

## Test GUI with graph

* Window is new format of canvas and it have all methods for drawing now
* also Window is window, so it can have widjets also
* updating graph visualisation looks like 
```Python
window.clear()
for connector1 in graph.connections:
    for connector2 in graph.connections[connector1]:
        window.create_line(graph.coordinates[connector1], graph.coordinates[connector2], width=5)
window.update()
```
I dont wanna make this to function, coz i have only 1 main cycle
* import time.sleep for constant fps
* test was succesfull

## Make formula to be alive

* i should structurise what i will use in cycle, so i will write different function, for different purpose.
* Functions will be contains in Functions.py
* i did it !
* also i wrote 2 functions, that look awesome like first

## Make video

* i use numpy for creating matrix with pixels and OpenCV for creating video
* i made class for comfort drawing in OpenCV, so i can integrate it to my code
* integration was succesfull
* also i added colors for some beuty

## Reformat files for more flexibility and comfortable adding new functions

* Structure of new format: 

- `Good_result` - good videos
- `Result_with_music` - media product
- `Functions` - functions that i will use in "main.py" and contains:
        - ```setup()``` - function, that will be use for one time in start of program
        - ```round()``` - function, that will be use for every time in cycle
- `GUI.py` - graphical output
    - ```randomcolor()``` - returns random color in html-style
    - ```Window()``` - class of drawing in window
        - ```.width``` - width of window in pixels
        - ```.height``` - height of window in pixels
        - ```.canvas``` - canvas that will be print
        - ```.__init__()```:
            - ```width``` - width of window in pixels
            - ```height``` - height of window in pixels
        - ```.create_line()``` - create line on ```canvas```
            - ```xy``` - coordinates of start point
            - ```xy1``` - coordinates of end point
            - ```color``` - color of line, default is (255, 255, 255)
            - ```random_color``` - if True color will be change to random color, default - False
            - ```**var``` - variables for Tkinter.Canvas.create_text()
        - ```.create_text()``` - create text on ```canvas```
            - ```xy``` - coordinates of left uppest point
            - ```text``` - text that will be write
            - ```**var``` - variables for Tkinter.Canvas.create_text()
        - ```.clear()``` - clear ```canvas``` and fill it by black
        - ```.update()``` - update window screen by ```canvas```
- `OpenCV.py` - video output
    - ```VideoWriter()``` - class of drawing in video
        - ```.fourcc``` - codec of video
        - ```.video``` - stream of video
        - ```.width``` - width of video in pixels
        - ```.height``` - height of video in pixels
        - ```.canvas``` - canvas that will be print at video
        - ```__init__()```
            - ```video_name``` - name of output file
            - ```fps``` - frames per second of output video
            - ```img_size``` - width and height of output video
        - ```.create_line()``` - create line on ```canvas```
            - ```xy0``` - coordinate of first point
            - ```xy1``` - coordinates of second point
            - ```color``` - color of line, default is (255, 255, 255)
            - ```random_color``` - if True color will be change to random color, default - False
        - ```.clear()``` - clear ```canvas``` and fill it by black
        - ```.update()``` - push ```canvas``` to stream
        - ```.release()``` - end record and save video
- `main.py` - file, for starting programm

* i will use ```python3 global``` for import modules in functions

# Video Editor for adding music and end correction video
* i will use MovAviVideoEditor for last correction