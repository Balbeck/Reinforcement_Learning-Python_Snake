import pygame
import random
import numpy as np
from enum import Enum
from collections import namedtuple

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

class Direction(Enum):
    LEFT = 1
    UP = 2
    RIGHT = 3
    DOWN = 4

Point = namedtuple('Point', 'x, y')


class SnakeAI():

	def __init__(self, n_width=10, n_heigth=10):
		# [ Screen dimension ] in pixels
		self.n_width_cells = n_width
		self.n_heigth_cells = n_heigth
		self.block_size = 40
		self.width = self.n_width_cells * self.block_size
		self.heigth = self.n_heigth_cells * self.block_size
		self.map = np.full((self.n_heigth_cells + 2, self.n_width_cells + 2), '0', dtype='<U1') # dtype: Unicode string de 1 char

		# [ Game init + display + speed ]
		self.speed = 5
		pygame.init()
		self.screen = pygame.display.set_mode((self.width, self.heigth))
		pygame.display.set_caption('[ 42 - Snake ]')
		self.font = pygame.font.SysFont('arial', 25)
		self.clock = pygame.time.Clock()

		# [ Snake - head + body]
		self.direction = Direction.RIGHT
		self.head = Point(self.width/2, self.heigth/2)
		self.snake = [
			self.head,
			Point(self.head.x - self.block_size, self.head.y),
			Point(self.head.x - (2*self.block_size), self.head.y),

		]

		# [ Score + Food ]
		self.score = 0
		self.red_apple: Point = Point(0, 0)
		self.green_apple_1: Point = Point(0, 0)
		self.green_apple_2: Point = Point(0, 0)

		self.red_apple: Point = self.place_item()
		self.green_apple_1: Point = self.place_item()
		self.green_apple_2: Point = self.place_item()

	def play(self):
		# - 1 - [ Get User Input ]
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()
				quit()
			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_LEFT:
					self.direction = Direction.LEFT
				elif event.key == pygame.K_RIGHT:
					self.direction = Direction.RIGHT
				elif event.key == pygame.K_UP:
					self.direction = Direction.UP
				elif event.key == pygame.K_DOWN:
					self.direction = Direction.DOWN

		# - 2 - [ Move ]
		self.move_head(self.direction)
		self.snake.insert(0, self.head)

		# - 3 - [ Check if Food or reduce snake size by the tail]
		if self.head in [self.red_apple, self.green_apple_1, self.green_apple_2]:
			if self.head == self.red_apple:
				self.score -= 1
				self.red_apple = self.place_item()
				self.snake.pop()
				self.snake.pop()
				if self.score <= -1:
					pygame.quit()
					return True, self.score
			elif self.head == self.green_apple_1:
				self.score += 1
				self.green_apple_1 = self.place_item()
			else: 
				self.score += 1
				self.green_apple_2 = self.place_item()
		else:
			self.snake.pop()	

		# - 4 - [ Check Collision / Game Over ]
		game_over = False
		if self.is_collision():
			game_over = True
			return game_over, self.score

		# - 5 - [ Update Display on Screen ]
		self.update_display()
		self.clock.tick(self.speed)

		# - 6 - [ Return Game Over and Score ]
		return game_over, self.score


	def place_item(self) -> Point :
		x = random.randint(0, (self.width - self.block_size)//self.block_size) * self.block_size
		y = random.randint(0, (self.heigth - self.block_size)//self.block_size) * self.block_size
		item = Point(x, y)
		apples = [self.red_apple, self.green_apple_1, self.green_apple_2] 
		snake = self.snake
		if item in snake or item in apples:
			self.place_item()
		return item
	
	def is_collision(self) -> bool :
		# [ Walls ]
		if self.head.x > self.width - self.block_size or self.head.x < 0 or self.head.y > self.heigth - self.block_size or self.head.y < 0:
			return True
		# [ Itself ]
		if self.head in self.snake[1:]:
			return True
		return False


	def update_display(self):
		self.screen.fill(BLACK)
		# self.emoji_font = pygame.font.Font("/System/Library/Fonts/Apple Color Emoji.ttc", 20)


		for pt in self.snake:
			pygame.draw.rect(self.screen, BLUE, pygame.Rect(pt.x, pt.y, self.block_size, self.block_size))
		pygame.draw.rect(self.screen, WHITE, pygame.Rect(self.head.x, self.head.y, self.block_size, self.block_size))

		# pygame.draw.rect(self.screen, RED, pygame.Rect(self.red_apple.x , self.red_apple.y, self.block_size, self.block_size))
		# pygame.draw.rect(self.screen, GREEN, pygame.Rect(self.green_apple_1.x , self.green_apple_1.y, self.block_size, self.block_size))
		# pygame.draw.rect(self.screen, GREEN, pygame.Rect(self.green_apple_2.x , self.green_apple_2.y, self.block_size, self.block_size))
		pygame.draw.circle(self.screen, RED, (self.red_apple.x + self.block_size // 2, self.red_apple.y + self.block_size // 2), self.block_size // 2)
		pygame.draw.circle(self.screen, GREEN, (self.green_apple_1.x + self.block_size // 2, self.green_apple_1.y + self.block_size // 2), self.block_size // 2)
		pygame.draw.circle(self.screen, GREEN, (self.green_apple_2.x + self.block_size // 2, self.green_apple_2.y + self.block_size // 2), self.block_size // 2)

		text = self.font.render("Score: " + str(self.score), True, WHITE)
		self.screen.blit(text, [0, 0])
		pygame.display.flip()


	def move_head(self, direction):
		x = self.head.x
		y = self.head.y
		if direction == Direction.RIGHT:
			x += self.block_size
		elif direction == Direction.LEFT:
			x -= self.block_size
		elif direction == Direction.DOWN:
			y += self.block_size
		elif direction == Direction.UP:
			y -= self.block_size
			
		self.head = Point(x, y)

	def get_current_state(self) -> dict:
		# [ create the map and the state]
		self.map = np.full((self.n_heigth_cells + 2, self.n_width_cells + 2), '0', dtype='<U1') # dtype: Unicode string de 1 char
		# add Walls
		self.map[0, :] = 'W'
		self.map[-1, :] = 'W'
		self.map[:, 0] = 'W'
		self.map[:, -1] = 'W'
		for elem in self.snake:
			# print(f'elem: {elem}')
			x = int(elem.x // self.block_size)
			y = int(elem.y // self.block_size)
			# print(f'x: {x}  y: {y}')
			self.map[x, y] = 'S'
		head = self.snake[0]
		self.map[int(head.x // self.block_size), int(head.y // self.block_size)] = 'H'
		self.map[int(self.red_apple.x // self.block_size), int(self.red_apple.y // self.block_size)] = 'R'
		self.map[int(self.green_apple_1.x // self.block_size), int(self.green_apple_1.y // self.block_size)] = 'G'
		self.map[int(self.green_apple_2.x // self.block_size), int(self.green_apple_2.y // self.block_size)] = 'G'
		print(self.map)
	
		x_line: [] = self.map[int(self.head.x // self.block_size), :]
		y_line: [] = self.map[:, int(self.head.y // self.block_size)]
		state = {
			'x': x_line,
			'y': y_line
		}
		# print(f'[ State ] :\n{state}')
		self.print_formated_current_state()
		return state



	def print_formated_current_state(self):
		x_head = int(self.head.x // self.block_size)
		y_head = int(self.head.y // self.block_size)
		formated_map_str = []
		for x in range(self.n_width_cells + 2):
			line = ""
			for y in range(self.n_heigth_cells + 2):
				if x == x_head or y== y_head:
					line += self.map[x, y]
				else:
					line += ' '
			formated_map_str.append(line)
		for i in range(len(formated_map_str)):
			print(formated_map_str[i])



if __name__ == '__main__':
	game = SnakeAI()
	# game = Snake(20, 20)

	current_state = game.get_current_state()
	# print(f'[ current_state ]: \n{current_state}')
	# print(f'[ formated_state ]:')
	# game.print_formated_current_state()

	# game_over = False
	# while not game_over:
	# 	game_over, score = game.play()
	# print(f'Final Score: {score}')
