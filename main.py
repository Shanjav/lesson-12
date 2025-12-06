import pgzrun

WIDTH = 870
HEIGHT = 650

marquee_box = Rect(0,0,880,80)

que_box = Rect(0,0,650, 150)

time_box = Rect(0,0,150, 150)

skip_box = Rect(0,0, 150, 330)

answer_box1 = Rect(0,0,300,150)

answer_box2 = Rect(0,0,300,150)

answer_box3 = Rect(0,0,300,150)

answer_box4 = Rect(0,0,300,150)

marquee_box.move_ip(0,0)
que_box.move_ip(20,100)
time_box.move_ip(700,100)
answer_box1.move_ip(20,270)
answer_box2.move_ip(370,270)
answer_box3.move_ip(20,450)
answer_box4.move_ip(370,450)
skip_box.move_ip(700,270)

score = 0
time_left = 10
is_game_over = False
question_file_name = "C:/Users/kashi/OneDrive/Desktop/P.G.D/lesson 10/questions.txt"
marquee_message = ""

answer_boxs = ["answer_box1", "answer_box2", "answer_box3", "answer_box4"]
questions = []

question_count = 0 #this is total q, not current
question_index = 0 # this is the currunt q

def draw():
    global marquee_message
    screen.clear()
    screen.fill("black")
    screen.draw.filled_rect(marquee_box,"black")
    screen.draw.filled_rect(que_box,"pink")
    screen.draw.filled_rect(time_box,"red")
    screen.draw.filled_rect(skip_box,"blue")



pgzrun.go()