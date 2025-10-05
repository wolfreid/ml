#First game in python
import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
SCREEN_TITLE = 'BRAVE RPG'
WHITE_COLOR = (255,255,255)
BLACK_COLOR = (0,0,0)
# SPEED = 0
#initialiaze the clock or framerate
# Implement enemy character class and bounds  checking 
clock = pygame.time.Clock()
pygame.font.init()
font = pygame.font.SysFont('comicsans', 75)

#load images

class Game:
    TICK_RATE = 60
    def __init__(self,image_path,title,width,height):
        self.title = title
        self.width = width
        self.height = height 
        self.game_screen = pygame.display.set_mode((width,height))#set THE game window
        self.game_screen.fill(WHITE_COLOR) 
        pygame.display.set_caption(title)

        background_image = pygame.image.load(image_path)
        self.image = pygame.transform.scale(background_image,(width,height))

    def run_game_loop(self,level_speed):
        is_game_over = False
        did_win = False
        direction = 0
        
        player = PlayerCharacter('player.png',375,700,50,50)
        villain = NonPlayerCharacter('enemy.png',20,600,50,50)
        villain.SPEED*=level_speed
        villain1 = NonPlayerCharacter('enemy.png',self.width - 40 ,450,50,50)
        villain1.SPEED*=level_speed
        villain2 = NonPlayerCharacter('enemy.png',20,200,50,50)
        villain2.SPEED*=level_speed
        treasure = GameObject('treasure.png',375,50,50,50)

        while not is_game_over:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    is_game_over = True
                #button is pressed
                elif event.type == pygame.KEYDOWN:
                    if event.key ==pygame.K_UP:
                        direction = 1
                    elif event.key ==pygame.K_DOWN:
                        direction = -1
                #button is non pressed
                elif event.type == pygame.KEYUP:
                    if event.key ==pygame.K_UP or event.key ==pygame.K_DOWN:
                        direction = 0
            #first is a surface,second is a color,third is a rect dimension -x,y pos and size        
    #pygame.draw.rect(game_screen,BLACK_COLOR,[350,350,100,100])
    #pygame.draw.circle(game_screen,BLACK_COLOR,(400,300),50)#в скобках положение круга - координаты, его центр 
    #update - standart function for games wich display a game

            #game_screen.blit(player_image,(375,375))
            self.game_screen.fill(WHITE_COLOR)
            self.game_screen.blit(self.image,(0,0))

            player.move(direction,self.height)
            player.draw(self.game_screen)

            villain.move(self.width)
            villain.draw(self.game_screen)
            
            treasure.draw(self.game_screen)

            if level_speed > 2:
                villain.move(self.width)
                villain.draw(self.game_screen)
            if level_speed > 4:
                villain.move(self.width)
                villain.draw(self.game_screen)


            if player.detect_collision(villain):
                is_game_over = True
                did_win = False
                text = font.render("You lose", True, BLACK_COLOR) 
                self.game_screen.blit(text,(275,350))
                pygame.display.update()
                clock.tick(5)
                # break
            elif player.detect_collision(treasure):
                is_game_over = True
                did_win = True
                text = font.render("You win", True, BLACK_COLOR) 
                self.game_screen.blit(text,(275,350))
                pygame.display.update()
                clock.tick(5)
                # break

            pygame.display.update()
            #set framerate
            clock.tick(self.TICK_RATE)#when var leave outside the class
#верхний уровень - принадлежит к любому обьекту 
        if did_win:
            self.run_game_loop(level_speed+0.5)
        else:
            return

class GameObject:
    def __init__(self,image_path,x,y,width,height):
       object_image = pygame.image.load(image_path)
       self.image = pygame.transform.scale(object_image,(width,height))
       self.x_pos = x
       self.y_pos = y
       self.width = width
       self.height = height
       #set graphics properties
    def draw(self,background):
        background.blit(self.image,(self.x_pos,self.y_pos))

class PlayerCharacter(GameObject):
    SPEED  = 10
    def __init__(self, image_path, x, y, width, height):
        super().__init__(image_path, x, y, width, height)
    def move(self,direction, max_height):
        
        if direction > 0:
            self.y_pos -= self.SPEED
        elif direction < 0:
            self.y_pos +=self.SPEED
        if self.y_pos >=max_height - 40:
            self.y_pos = max_height - 40


    def detect_collision(self,other_body):
        if self.y_pos > other_body.y_pos+other_body.height:# if object position above on enemy position
            return False
        elif self.y_pos +self.height < other_body.y_pos:
            return False
        if self.x_pos > other_body.x_pos + other_body.width:
            return False
        elif self.x_pos +self.width < other_body.x_pos:
            return False    
        return True

class NonPlayerCharacter(GameObject):
    SPEED  = 10
    def __init__(self, image_path, x, y, width, height):
        super().__init__(image_path, x, y, width, height)
    def move(self,max_width):
        if self.x_pos <=20:
            self.SPEED = abs(self.SPEED)
        elif self.x_pos >=max_width - 40:
            self.SPEED = -abs(self.SPEED)
        self.x_pos +=self.SPEED




pygame.init()

new_game = Game("background.png",SCREEN_TITLE,SCREEN_WIDTH,SCREEN_HEIGHT)
new_game.run_game_loop(1)
#player_image = pygame.image.load('player.png')
#player_image = pygame.transform.scale(player_image,(50,50))

# if is_game_over = False then continue to run the loop
# if QUIT event was called then game over then quit  the loop 


pygame.quit()
quit()


