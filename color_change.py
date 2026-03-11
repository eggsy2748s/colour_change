from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

color = [1,0,0]

def display():
    glClear(GL_COLOR_BUFFER_BIT)

    glColor3f(color[0],color[1],color[2])

    glBegin(GL_QUADS)
    glVertex2f(-0.3,-0.3)
    glVertex2f(0.3,-0.3)
    glVertex2f(0.3,0.3)
    glVertex2f(-0.3,0.3)
    glEnd()

    glFlush()

def keyboard(key,x,y):
    global color

    if key == b'r':
        color = [1,0,0]

    elif key == b'g':
        color = [0,1,0]

    elif key == b'b':
        color = [0,0,1]

    glutPostRedisplay()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(600,600)
    glutCreateWindow(b"Color Change using Keyboard")

    glClearColor(1,1,1,1)
    gluOrtho2D(-1,1,-1,1)

    glutDisplayFunc(display)
    glutKeyboardFunc(keyboard)

    glutMainLoop()

main()