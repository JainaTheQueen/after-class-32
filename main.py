import pygame
import sys
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Pygame Game")
BACKGROUND_COLOR = (50, 150, 200)  
TEXT_COLOR = (255, 255, 255)     
font = pygame.font.SysFont(None, 48)
text = font.render("Welcome to My First Pygame Game!", True, TEXT_COLOR)
text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(BACKGROUND_COLOR)
    screen.blit(text, text_rect)
    pygame.display.flip()
pygame.quit()
sys.exit()
