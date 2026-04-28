import pygame
import random

# Экран өлшемдері
WIDTH, HEIGHT = 800, 600
BLOCK_SIZE = 20

class SnakeGame:
    def __init__(self, username, player_id):
        self.username = username
        self.player_id = player_id
        pygame.mixer.init() # Дыбысты іске қосу
        
        # Assets (суреттер мен дыбыстарды) жүктеу
        try:
            self.head_img = pygame.image.load("assets/snake_head.png")
            self.head_img = pygame.transform.scale(self.head_img, (20, 20))
            self.apple_img = pygame.image.load("assets/apple.png")
            self.apple_img = pygame.transform.scale(self.apple_img, (20, 20))
            self.wall_img = pygame.image.load("assets/wall.png")
            self.wall_img = pygame.transform.scale(self.wall_img, (20, 20))
            
            self.eat_sound = pygame.mixer.Sound("assets/eat.wav")
            self.over_sound = pygame.mixer.Sound("assets/game_over.wav")
            self.has_assets = True
        except:
            print("Assets жүктелмеді!")
            self.has_assets = False
            
        self.reset()

    def reset(self):
        """ Ойынды бастапқы күйге келтіру """
        self.snake = [[100, 100], [80, 100], [60, 100]]
        self.direction = "RIGHT"
        self.score, self.level = 0, 1
        self.obstacles = [] # Кедергілер
        self.food = self.spawn_item([]) # Алма
        self.poison = self.spawn_item([self.food]) # Улы тамақ
        self.game_over = False

    def spawn_item(self, avoid):
        """ Заттарды бос орынға шығару """
        while True:
            pos = [random.randrange(0, WIDTH // BLOCK_SIZE) * BLOCK_SIZE,
                   random.randrange(0, HEIGHT // BLOCK_SIZE) * BLOCK_SIZE]
            if pos not in self.snake and pos not in self.obstacles and pos not in avoid:
                return pos

    def update(self):
        """ Жыланның қозғалысы мен тамақ жеуі """
        if self.game_over: return
        
        head = list(self.snake[0])
        if self.direction == "UP": head[1] -= BLOCK_SIZE
        elif self.direction == "DOWN": head[1] += BLOCK_SIZE
        elif self.direction == "LEFT": head[0] -= BLOCK_SIZE
        elif self.direction == "RIGHT": head[0] += BLOCK_SIZE

        # Соқтығысуды тексеру (Қабырға немесе кедергі)
        if (head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT 
            or head in self.snake or head in self.obstacles):
            if self.has_assets: self.over_sound.play()
            self.game_over = True
            return

        self.snake.insert(0, head)
        
        # 1. Алма жеу логикасы
        if head == self.food:
            if self.has_assets: self.eat_sound.play()
            self.score += 10
            self.food = self.spawn_item([self.poison])
            # Әр 50 ұпай сайын деңгей өседі және кедергі қосылады
            if self.score % 50 == 0:
                self.level += 1
                self.obstacles.append(self.spawn_item([self.food, self.poison]))
        
        # 2. Улы тамақ жеу логикасы
        elif head == self.poison:
            if self.has_assets: self.over_sound.play() # Уланған дыбыс
            self.poison = self.spawn_item([self.food])
            if len(self.snake) > 2:
                self.snake.pop() # Жылан 2 блокқа қысқарады
                self.snake.pop()
            else:
                self.game_over = True # Тым қысқа болса өледі
        
        else:
            self.snake.pop() # Ештеңе жемесе, құйрығын өшіру (қозғалыс)

    def draw(self, screen, color):
        """ Барлығын экранға салу """
        # Кедергілерді салу
        for o in self.obstacles:
            if self.has_assets: screen.blit(self.wall_img, (o[0], o[1]))
            else: pygame.draw.rect(screen, (100,100,100), (o[0], o[1], 20, 20))
            
        # Жыланды салу
        for i, s in enumerate(self.snake):
            if i == 0 and self.has_assets: screen.blit(self.head_img, (s[0], s[1]))
            else: pygame.draw.rect(screen, color, (s[0], s[1], 20, 20))
            
        # Алманы салу
        if self.has_assets: screen.blit(self.apple_img, (self.food[0], self.food[1]))
        else: pygame.draw.rect(screen, (0,255,0), (self.food[0], self.food[1], 20, 20))
        
        # Улы тамақты салу (Қызыл шеңбер)
        pygame.draw.circle(screen, (255,0,0), (self.poison[0]+10, self.poison[1]+10), 8)