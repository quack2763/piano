from pygame import rect
from EFFECT import draw_key_effect

def draw_keys(screen, key_rects, pressed_keys):
    for i, rect in enumerate(key_rects):
        is_pressed=i in pressed_keys
        draw_key_effect(screen, rect, is_pressed)
def create_key_rects(num_keys, start_x=50, start_y=50, key_width=100, key_height=250):
    rects = []
    for i in range(num_keys):
        x = start_x + key_width * i
        rects.append(rect)
    return rect