from main import *
import sys
from snake import Snake
from food import food

class MainClass:
    def __init__(self):
        pygame.init()
        self.display = pygame.display.set_mode((width,height))
        pygame.display.set_caption("snake Game")
        self.font = pygame.font.SysFont(None, 32)
        
        self.clock = pygame.time.Clock()
        self.state = start
        self.reset()
        
    def menu(self, text, color, y_offset=0):
        surface = self.font.render(text, True, color)
        rect = surface.get_rect(
            center=(width // 2, height // 2 + y_offset)
        )
        self.display.blit(surface, rect)
        
    
    def handle_events(self):
        
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                if self.state == start:
                    if event.key == pygame.K_p:
                        self.state = play
                        
                    elif event.key == pygame.K_i:
                        self.state = rules
                        
                if self.state == rules:
                    if event.key == pygame.K_b:
                        self.state = start
                        
                    elif event.key == pygame.K_q:
                        self.state = quitGame
                        
                
                    
                        
                

                elif self.state == endGame:
                    if event.key == pygame.K_ESCAPE:
                        self.reset()
                        self.state = play

                elif self.state == play:
                    if event.key == pygame.K_UP:
                        self.snake.direction((0, -cellSize))
                    elif event.key == pygame.K_DOWN:
                        self.snake.direction((0, cellSize))
                    elif event.key == pygame.K_LEFT:
                        self.snake.direction((-cellSize, 0))
                    elif event.key == pygame.K_RIGHT:
                        self.snake.direction((cellSize, 0))
                        
                

    def collisions(self):
        head_x,head_y = self.snake.body[0]

        # Hit the wall
        if (
            head_x < 0 or head_x >= width or
            head_y < 0 or head_y >= height
        ):
            self.state = endGame

        # Hit itself
        if self.snake.snake_contact():
            self.state = endGame

        # Eat food
        if self.snake.body[0] == self.food.cell:
            self.snake.Grow()
            self.food = food(self.snake.body)
            self.score += 1
            
    def snake_speed(self):
        if self.score <= 5:
            return 5
        elif self.score <= 10:
            return 8
        else:
            return 12
        
            
            

    def update(self):       
        if self.state == play:
            self.snake.move()
            self.collisions()
            
    def reset(self):
        self.snake = Snake()
        self.food = food(self.snake.body)
        self.score = 0
        
   

    def draw(self):
        self.display.fill((0,0,0))

        if self.state == start:
            self.menu("Snake Game", (0,225,0), -30)
            self.menu("Press  'p' to play", (225,225,225), 20)
            self.menu("Press  'i' for instructions", (225,225,225), 40)
            self.menu("Press  'q' to quit game", (225,225,225), 60)
            
        if self.state == rules:
            self.menu("1. Eat food to grow", (225,225,225), -10)
            self.menu("2. Avoid hitting yourself or walls", (225,225,225), 20)
            self.menu("3. Use ARROW buttons to move in directions" , (225,225,225), 40)
            self.menu(" press 'b' to go back to main menu", (57,28,25), 95)
            
            self.menu("GOODLUCK!!", (225,225,225), 65)
            
                   
            
           
        elif self.state == play:
            self.snake.drawSnake(self.display)
            self.food.drawFood(self.display)

            score_text = self.font.render(
                f"Score: {self.score}", True, (225,225,225)
            )
            self.display.blit(score_text, (10, 10))

        elif self.state == endGame:
            self.menu("Game over", (0,0,225), -30)
            self.menu(f"Score: {self.score}", (225,225,225), 10)
            self.menu("Press  'Esc' to restart", (225,225,225), 40)
            
        


        pygame.display.flip()

    def run(self):
        while True:
            level = self.snake_speed()
            self.clock.tick(level)
            self.handle_events()
            self.update()
            self.draw()



if __name__ == "__main__":
    MainClass().run()
