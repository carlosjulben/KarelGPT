from graphics.graphics import Canvas
from PIL import Image

CANVAS_WIDTH = 1520
CANVAS_HEIGHT = 760
L = 30
    
KAREL_INTRO = "Hi, I am Karel, how can I help you?"

def intro_question(canvas):
    text = canvas.create_text(L, L, KAREL_INTRO, anchor='w', color='black', font='Arial 10')
    return text

def background(canvas):

    rect = canvas.create_rectangle(0, 0, CANVAS_WIDTH, CANVAS_HEIGHT, 'dark slate gray')
    return rect

def ai_answer(canvas, text, i):

    text = canvas.create_text(L, L*(i*2+1), text, anchor='w', color='black', font='Arial 10')
    return text

def user_question(canvas, text, i):

    text = canvas.create_text((CANVAS_WIDTH*2)/3, L*(i*2), text, anchor='w', color='black', font='Arial 10')
    return text
    