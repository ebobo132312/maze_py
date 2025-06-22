import pygame
import sys
import random
import heapq
from collections import deque

# Инициализация Pygame
pygame.init()


# Константы
CELL_SIZE = 30
WALL_THICKNESS = 2
COLORS = {
    'background': (10, 10, 40),
    'wall': (70, 130, 180),
    'path': (255, 215, 0),
    'start': (50, 205, 50),
    'end': (220, 20, 60),
    'solution': (138, 43, 226),
    'visited': (30, 144, 255)
}
