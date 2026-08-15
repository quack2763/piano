import pygame
from settings import white, grey, black

def draw_key_effect(screen, rect, is_pressed):
    screen.fill(white)
    base_color=grey if is_pressed else(white)
    border_color=black
    pygame.draw.rect(screen, border_color, rect, border_radius=8)
    pygame.draw.rect(screen, base_color, rect, width=2, border_radius=8)
    