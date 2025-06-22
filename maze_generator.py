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

    def generate_dfs(self):
        """Генерация лабиринта с помощью алгоритма DFS"""
        # Начинаем с начальной точки
        stack = [(1, 1)]
        self.maze[1][1] = 0
        
        while stack:
            current = stack[-1]
            x, y = current
            
            # Получаем непосещенных соседей (через две клетки)
            neighbors = []
            for dx, dy in [(0, 2), (2, 0), (0, -2), (-2, 0)]:
                nx, ny = x + dx, y + dy
                if 0 < nx < self.height-1 and 0 < ny < self.width-1 and self.maze[nx][ny] == 1:
                    neighbors.append((nx, ny, (x + dx//2, y + dy//2)))
            
            if neighbors:
                # Выбираем случайного соседа
                nx, ny, wall = random.choice(neighbors)
                self.maze[nx][ny] = 0  # Делаем клетку проходом
                self.maze[wall[0]][wall[1]] = 0  # Убираем стену
                stack.append((nx, ny))
            else:
                # Возвращаемся назад
                stack.pop()
    
    def generate_prim(self):
        """Генерация лабиринта с помощью алгоритма Прима"""
        # Начальная точка
        x, y = 1, 1
        self.maze[x][y] = 0
        
        # Список стен
        walls = []
        for dx, dy in [(0, 2), (2, 0), (0, -2), (-2, 0)]:
            nx, ny = x + dx, y + dy
            if 0 < nx < self.height-1 and 0 < ny < self.width-1:
                walls.append((nx, ny, (x + dx//2, y + dy//2)))
        
        while walls:
            # Выбираем случайную стену
            wall_idx = random.randint(0, len(walls)-1)
            x, y, wall = walls[wall_idx]
            del walls[wall_idx]
            
            # Проверяем, ведет ли стена к непосещенной клетке
            if self.maze[x][y] == 1:
                # Делаем клетку проходом и убираем стену
                self.maze[x][y] = 0
                self.maze[wall[0]][wall[1]] = 0
                
                # Добавляем новые стены
                for dx, dy in [(0, 2), (2, 0), (0, -2), (-2, 0)]:
                    nx, ny = x + dx, y + dy
                    if 0 < nx < self.height-1 and 0 < ny < self.width-1 and self.maze[nx][ny] == 1:
                        walls.append((nx, ny, (x + dx//2, y + dy//2)))
    
    
    def solve_bfs(self):
        """Решение лабиринта с помощью BFS"""
        self.solution = []
        self.visited = set()
        queue = deque()
        queue.append((self.start, [self.start]))  # (position, path)
        
        while queue:
            (x, y), path = queue.popleft()
            
            if (x, y) == self.end:
                self.solution = path
                return True
                
            if (x, y) in self.visited:
                continue
                
            self.visited.add((x, y))
            
            for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.height and 0 <= ny < self.width:
                    if self.maze[nx][ny] == 0 and (nx, ny) not in self.visited:
                        queue.append(((nx, ny), path + [(nx, ny)]))
        
        return False

    def solve_a_star(self):
        """Решение лабиринта с помощью алгоритма A*"""
        self.solution = []
        self.visited = set()
        
        # Эвристическая функция (манхэттенское расстояние)
        def heuristic(pos):
            return abs(pos[0] - self.end[0]) + abs(pos[1] - self.end[1])
        
        # Приоритетная очередь: (f_score, position, path)
        queue = [(heuristic(self.start), self.start, [self.start])]
        heapq.heapify(queue)
        
        while queue:
            _, (x, y), path = heapq.heappop(queue)
            
            if (x, y) == self.end:
                self.solution = path
                return True
                
            if (x, y) in self.visited:
                continue
                
            self.visited.add((x, y))
            
            for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < self.height and 0 <= ny < self.width:
                    if self.maze[nx][ny] == 0 and (nx, ny) not in self.visited:
                        new_path = path + [(nx, ny)]
                        g_score = len(new_path)  # cost so far
                        f_score = g_score + heuristic((nx, ny))
                        heapq.heappush(queue, (f_score, (nx, ny), new_path))
        
        return False

    def draw_maze(self, screen, show_solution=False, show_visited=False):
        """Отрисовка лабиринта на экране Pygame"""
        screen.fill(COLORS['background'])
        
        # Отрисовка клеток
        for i in range(self.height):
            for j in range(self.width):
                x = j * CELL_SIZE
                y = i * CELL_SIZE
                
                if self.maze[i][j] == 1:
                    pygame.draw.rect(screen, COLORS['wall'], 
                                    (x, y, CELL_SIZE, CELL_SIZE))
                else:
                    # Отрисовка пути решения
                    if show_solution and (i, j) in self.solution:
                        pygame.draw.rect(screen, COLORS['solution'], 
                                        (x, y, CELL_SIZE, CELL_SIZE))
                    # Отрисовка посещенных клеток
                    elif show_visited and (i, j) in self.visited:
                        pygame.draw.rect(screen, COLORS['visited'], 
                                        (x, y, CELL_SIZE, CELL_SIZE))
                    # Стартовая точка
                    elif (i, j) == self.start:
                        pygame.draw.rect(screen, COLORS['start'], 
                                        (x, y, CELL_SIZE, CELL_SIZE))
                    # Конечная точка
                    elif (i, j) == self.end:
                        pygame.draw.rect(screen, COLORS['end'], 
                                        (x, y, CELL_SIZE, CELL_SIZE))
                    # Путь
                    else:
                        pygame.draw.rect(screen, COLORS['path'], 
                                        (x, y, CELL_SIZE, CELL_SIZE))
        
        # Отрисовка сетки
        for i in range(self.height + 1):
            pygame.draw.line(screen, (0, 0, 0), 
                           (0, i * CELL_SIZE), 
                           (self.width * CELL_SIZE, i * CELL_SIZE), 
                           WALL_THICKNESS)
        for j in range(self.width + 1):
            pygame.draw.line(screen, (0, 0, 0), 
                           (j * CELL_SIZE, 0), 
                           (j * CELL_SIZE, self.height * CELL_SIZE), 
                           WALL_THICKNESS)
        
        pygame.display.flip()
    

# Основная функция
def main():
    # Создаем генератор лабиринтов
    maze = MazeGenerator(25, 25)
    
    # Инициализация экрана Pygame
    screen_width = maze.width * CELL_SIZE
    screen_height = maze.height * CELL_SIZE
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Генератор Лабиринтов")
    
    # Генерация лабиринта
    maze.generate_dfs()
    
    # Флаги для отображения
    show_solution = False
    show_visited = False
    
    # Главный цикл
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_g:
                    # Генерируем новый лабиринт
                    maze = MazeGenerator(25, 25)
                    maze.generate_dfs()
                    show_solution = False
                    show_visited = False
                elif event.key == pygame.K_d:
                    # Генерируем DFS лабиринт
                    maze = MazeGenerator(25, 25)
                    maze.generate_dfs()
                    show_solution = False
                    show_visited = False
                elif event.key == pygame.K_p:
                    # Генерируем лабиринт алгоритмом Прима
                    maze = MazeGenerator(25, 25)
                    maze.generate_prim()
                    show_solution = False
                    show_visited = False
                elif event.key == pygame.K_s:
                    # Решаем лабиринт с помощью BFS
                    maze.solve_bfs()
                    show_solution = True
                elif event.key == pygame.K_a:
                    # Решаем лабиринт с помощью A*
                    maze.solve_a_star()
                    show_solution = True
                elif event.key == pygame.K_v:
                    # Переключаем отображение посещенных клеток
                    show_visited = not show_visited
        
        # Отрисовка лабиринта
        maze.draw_maze(screen, show_solution, show_visited)
    
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()