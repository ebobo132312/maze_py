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

lass MazeGenerator:
    def __init__(self, width=15, height=15):
        """
        Инициализация генератора лабиринтов
        
        :param width: Ширина лабиринта (в клетках)
        :param height: Высота лабиринта (в клетках)
        """
        self.width = width
        self.height = height
        self.maze = []
        self.start = (0, 0)
        self.end = (height-1, width-1)
        self.solution = []
        self.visited = set()
        self.initialize_maze()
    
    def initialize_maze(self):
        """Создание начального лабиринта (все стены)"""
        # 0 = проход, 1 = стена
        self.maze = [[1 for _ in range(self.width)] for _ in range(self.height)]
        
        # Создаем границы
        for i in range(self.height):
            self.maze[i][0] = 1
            self.maze[i][self.width-1] = 1
        for j in range(self.width):
            self.maze[0][j] = 1
            self.maze[self.height-1][j] = 1
        
        # Устанавливаем вход и выход
        self.maze[0][1] = 0
        self.maze[self.height-1][self.width-2] = 0
        self.start = (0, 1)
        self.end = (self.height-1, self.width-2)
    