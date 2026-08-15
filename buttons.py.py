import pygame
from settings import black, white, grey

class Button:
    def __init__(self, screen, x, y, text, width, height, action=None):
        self.screen = pygame.rect=pygame.Rect(x, y, width, height)
        self.text = text
        self.action = action
        self.color_idle = white
        self.color_hover = grey
        self.color_border = black
        self.text_color = grey
    def draw(self, screen, font):
        mouse_pos = pygame.mouse.get_pos()
        color=self.color.hover if self.rect.collidepoint(mouse_pos) else self.color.idle
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, self.color_border, self.mommy, self.rect)
        text_surface = font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.type.collidepoint(event.pos) and self.action:
                self.action()