from turtle import *
import random

screen = getscreen()
screen.bgcolor("white")
# Черепашка, що малює піксель-арт
painter = Turtle()
painter.speed(0)
painter.penup()
painter.ht()



# Кольори для пікселів (кожен колір відповідає цифрі в pic_map за індексом)
# приклад кольору: "#f8efc0" – світло-жовтий
colors_map = []


# піксель-арт у вигляді рядків, 
# де кожна цифра – це індекс кольору в colors_map
pic_map = [

]


# дописати змінні: 
# розмір пікселя, початкові координати (x, y) 





# Написати фукцію draw_row, що малює 1 рядок піксель-арту






# ---- Вивід текстів ----
writer = Turtle()
writer.ht()
writer.penup()
writer.goto(0, 150)

def info(text, col="green"):
    writer.color(col)
    writer.clear()
    writer.write(text, align="center", font=("Arial", 20, "normal"))
    
def info_temp(text, ms=800, col="green"): 
    info(text, col)
    screen.ontimer(writer.clear, ms)
    
# ---- Клас гравця ----
class Player(Turtle):
    errors = 0
    def __init__(self, game):
        super().__init__(shape="square")
        self.color("green")
        self.penup()
        self.speed(0)
        self.goto(-300,0)
        self.game = game
        screen.onkey(self.left_, "Left")
        screen.onkey(self.right_, "Right")
        screen.onkey(self.up_, "Up")
        screen.onkey(self.down_, "Down")

    def left_(self): self.move(180)
    def right_(self): self.move(0)
    def up_(self): self.move(90)
    def down_(self): self.move(-90)

    def move(self, angle):
        self.setheading(angle)
        self.forward(20)
        self.check_collision()

    def check_collision(self):
        for ans in self.game.answers:
            if ans.isvisible() and self.distance(ans) < 20:
                if ans.is_right:
                    ans.ht()
                    ans.text.clear()
                    info_temp("Правильно!", 700)
                    self.game.draw_part()
                    screen.ontimer(self.game.next_level, 700)
                else:
                    ans.ht()
                    ans.text.clear()
                    Player.errors += 1
                    info_temp("Неправильно!", 500, "red")

# ---- Клас відповіді ----
class Answer(Turtle):
    def __init__(self, x, y, text, is_right, text_color="black"):
        super().__init__("turtle")
        self.penup()
        self.speed(8)
        self.goto(x,y)
        self.is_right = is_right
        self.text = Turtle()
        self.text.ht()
        self.text.penup()
        self.text.speed(8)
        self.text.goto(x+20, y-8)
        self.text.color(text_color)
        self.text.write(text, font=("Arial", 14, "normal"))

# ---- Клас гри ----
class Game:
    def __init__(self):
        self.current = 0
        self.row_index = 0
        self.player = Player(self)
        self.text_colors = ["black", "darkred", "blue", "purple", "darkgreen", "brown"]
        # список рівнів, кожен рівень – це список кортежів 
        # (текст відповіді, чи правильна відповідь)
        self.levels_data = []


    # Написати метод make_level, що приймає правильну відповідь
    # і будь-яку кількість неправильних. 
    # І зберігає їх у self.levels_data
    def make_level(self, correct, *incor):
        pass # видалиить цей рядок і дописати код
    
    

    def load_level(self):
        if hasattr(self, "answers"):
            for ans in self.answers:
                ans.text.clear()
                ans.ht()

        self.answers = []
        data = self.levels_data[self.current]

        y_positions = [-120, -40, 40, 120]
        random.shuffle(y_positions)
        x_positions = [-200, -160, -150, -140]
        random.shuffle(x_positions)

        for i, (word, is_right) in enumerate(data):
            x = x_positions[i]
            y = y_positions[i]
            color = random.choice(self.text_colors)
            ans = Answer(x, y, word, is_right, text_color=color)
            self.answers.append(ans)

    # Написати метод draw_part, 
    # що малює наступний рядок піксель-арту
    # використовуючи змінну self.row_index
    def draw_part(self):
        pass # видалиить цей рядок і дописати код




    def next_level(self):
        self.current += 1
        if self.current < len(self.levels_data):
            self.load_level()
        else:
            info(f"Гру закінчено! Помилок: {Player.errors}", "orange")

# ---- Запуск гри через клас Game ----
game = Game()
game.make_level("1", "2", "3", "4")
game.make_level("1", "C++", "Java", "Pascal")
# дописати стільки рівнів, скільки є ліній у pic_map




# завантаження першого рівня
game.load_level()


screen.listen()
done()
