import time
import pgzrun

WIDTH= 1000
HEIGHT= 800
TITLE= "Quiz Master"

marquee_box=Rect((0,0),(1000,80))
question_box=Rect((0,0),(650,150))
timer_box=Rect((0,0),(200,200))
answer_box1=Rect((0,0),(300,150))
answer_box2=Rect((0,0),(300,150))
answer_box3=Rect((0,0),(300,150))
answer_box4=Rect((0,0),(300,150))
skip_box=Rect((0,0),(200,300))

score= 0
time_left= 10
questions_file= "questions.txt"
marquee_msg= ""
is_game_over= False
answer_boxes= [answer_box1,answer_box2,answer_box3,answer_box4]
questions= []
question_count= 0
question_index= 0

marquee_box.move_ip(0,0)
question_box.move_ip(20,100)
timer_box.move_ip(700,100)
skip_box.move_ip(700,350)
answer_box1.move_ip(20,350)
answer_box2.move_ip(370,350)
answer_box3.move_ip(20,550)
answer_box4.move_ip(370,550)

def draw():
    global marquee_msg
    screen.clear()
    screen.fill(color="black")
    screen.draw.filled_rect(marquee_box, ("blue"))
    screen.draw.filled_rect(question_box, ("navy blue"))
    screen.draw.filled_rect(timer_box, ("navy blue"))
    screen.draw.filled_rect(skip_box, ("dark green"))
    for i in answer_boxes:
        screen.draw.filled_rect(i, ("orange"))
    
    marquee_msg= f"Welcome to Quiz Master.... Q:{question_index} of {question_count}"
    screen.draw.textbox(marquee_msg,marquee_box,color="white")

    screen.draw.textbox(str(time_left),timer_box, color="white")
    screen.draw.textbox("Skip",skip_box,color="black",angle=-90)

    screen.draw.textbox(x[0],question_box,color="white")
    
    index=1
    for i in answer_boxes:
        screen.draw.textbox(x[index],i,color="white")
        index+=1

def read_next_q():
    global question_index
    question_index+=1
    return questions.pop(0).split(",")

def read_Q_file():
    global questions,question_count
    q_file=open(questions_file,"r")
    for i in q_file:
        questions.append(i)
        question_count+=1
    q_file.close()    

def on_mouse_down(pos):
    index=1
    for i in answer_boxes:
        if i.collidepoint(pos):
            if index is int(x[5]):
                correct_answer()
            else:
                game_over()
        index=index+1
    if skip_box.collidepoint(pos):
        skip_question()

def correct_answer():
    global questions, score, time_left, x
    score+=1
    if questions:
        x=read_next_q()
        time_left=10
    else:
        game_over()

def game_over():
    global time_left,x,is_game_over
    
    message=f"game over! you got {score} questions correct"
    x=[message,"-","-","-","-",5]
    time_left=0
    is_game_over=True

def skip_question():
    global x, is_game_over,time_left
    if x and not is_game_over:
        x=read_next_q()
        time_left=10
    else:
        game_over()
    
def update_time_left():
    global time_left
    if time_left:
        time_left-=1
    else:
        game_over()


def move_marquee():
    marquee_box.x=marquee_box.x-2
    if marquee_box.right<0:
        marquee_box.left=WIDTH

def update():
    move_marquee()

read_Q_file()
x= read_next_q()
print(x)
clock.schedule_interval(update_time_left,1 )
pgzrun.go()