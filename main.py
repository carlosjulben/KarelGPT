import genai_llm as llm
import screen as sc
from graphics.graphics import Canvas

CANVAS_WIDTH = 1520
CANVAS_HEIGHT = 760
L = 30

def main():    
    
    program_start = input("Hi, do you want to start?: ")
    program_start = program_start.lower()

    if program_start == "yes":
        canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT, 'KarelGPT')
        background = sc.background(canvas)
        sc.intro_question(canvas)

        count = 1

        while program_start == "yes":
            question = input("Hi again, how can I help you?: ")
            answer = llm.generate_answer(question)

            sc.user_question(canvas, question, count)
            sc.ai_answer(canvas, answer, count)
            count += 1

    else:
        print("Ok, maybe later")

if __name__ == '__main__':
    main()