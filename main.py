import pygame
import sys
from db import get_or_create_player, save_game_result, get_personal_best
from game import SnakeGame

pygame.init()
screen = pygame.display.set_mode((800, 600))
font = pygame.font.SysFont("Arial", 24)
clock = pygame.time.Clock()

def get_username():
    """ Атын сұрау терезесі """
    u = ""
    while True:
        screen.fill((50,50,50))
        txt = font.render(f"Enter Name: {u}", True, (255,255,255))
        screen.blit(txt, (300, 250))
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_RETURN and u: return u
                elif e.key == pygame.K_BACKSPACE: u = u[:-1]
                else: u += e.unicode
        pygame.display.flip()

def play(username, p_id):
    g = SnakeGame(username, p_id)
    best = get_personal_best(p_id)
    
    while not g.game_over:
        screen.fill((0,0,0))
        for e in pygame.event.get():
            if e.type == pygame.QUIT: pygame.quit(); sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_UP and g.direction != "DOWN": g.direction = "UP"
                if e.key == pygame.K_DOWN and g.direction != "UP": g.direction = "DOWN"
                if e.key == pygame.K_LEFT and g.direction != "RIGHT": g.direction = "LEFT"
                if e.key == pygame.K_RIGHT and g.direction != "LEFT": g.direction = "RIGHT"
        
        g.update()
        g.draw(screen, (0,255,0))
        
        # Ақпаратты шығару
        info = font.render(f"Score: {g.score}  Level: {g.level}  Best: {best}", True, (255,255,255))
        screen.blit(info, (10, 10))
        
        pygame.display.flip()
        # БАСЫНДАҒЫ ЖЫЛДАМДЫҚ: 7 (тез емес, ыңғайлы)
        clock.tick(7 + g.level) 
        
    save_game_result(p_id, g.score, g.level)

def main():
    user = get_username()
    p_id = get_or_create_player(user)
    while True:
        play(user, p_id) # Ойын аяқталса қайта бастау

if __name__ == "__main__":
    main()