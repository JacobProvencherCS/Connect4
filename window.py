# todo (main goal) : display a Connect4
"""
[ ] [ ] [ ] [ ] [ ] [ ] [ ]
[ ] [ ] [ ] [ ] [ ] [ ] [ ]
[ ] [ ] [ ] [ ] [ ] [ ] [ ]
[ ] [ ] [ ] [2] [ ] [ ] [ ]
[ ] [2] [1] [1] [ ] [ ] [ ]
[1] [2] [1] [2] [ ] [ ] [ ]
"""

import pyglet
import enum

class Colors(enum):
    pass

# todo (partial goal) : draw an 7x6 grid using circle and such that it adapts to best fit window's size.

window = pyglet.window.Window(960, 540)
pyglet.gl.Config(sample_buffers=1, samples=4, double_buffer=True)

outer_circle = pyglet.shapes.Circle(100, 100, 150, segments=100, color=(255, 0, 0))
inner_circle = pyglet.shapes.Circle(100, 100, 130, segments=100, color=(0, 0, 0))

# todo : how to have only circle contour?


@window.event
def on_draw():
    window.clear()
    outer_circle.draw()
    inner_circle.draw()

pyglet.app.run()
