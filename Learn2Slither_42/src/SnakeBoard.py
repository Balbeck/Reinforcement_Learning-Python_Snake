import pygame
import random
import numpy as np
from enum import Enum
from collections import namedtuple
from PygameDisplay import PygameDisplay

EMPTY_CELL_REWARD = -0.1
RED_APPLE_REWARD = -5
HIT_WALL_REWARD = -100
GREEN_APPLE_REWARD = 100

class Direction(Enum):
    LEFT = 1
    UP = 2
    RIGHT = 3
    DOWN = 4

Point = namedtuple('Point', 'x, y')


class SnakeBoard():

	def __init__(self, n_width=10, n_heigth=10, display=False):
		# [ Screen dimension ] in pixels
		self.n_width_cells = n_width
		self.n_heigth_cells = n_heigth
		self.map = np.full((self.n_heigth_cells + 2, self.n_width_cells + 2), '0', dtype='<U1') # dtype: Unicode string de 1 char

		# [ Snake - head + body]
		self.head = Point(0, 0)
		self.snake = []
		self.direction = self.init_randow_snake()

		# [ Reward + Score + Food ]
		self.reward = 0
		self.score = 0
		self.red_apple: Point = Point(0, 0)
		self.green_apple_1: Point = Point(0, 0)
		self.green_apple_2: Point = Point(0, 0)

		self.red_apple: Point = self.place_item()
		self.green_apple_1: Point = self.place_item()
		self.green_apple_2: Point = self.place_item()
		# print(f'snake: {self.snake}, R: {self.red_apple}, G1:{self.green_apple_1}, G2:{self.green_apple_2}')

		# [ Pygame display ]
		self.speed = 5
		self.display = display
		self.pygamedisplay = None
		if (display == True):
			print(f'PygameDisplay: [ {self.display} ]')
			self.pygamedisplay = PygameDisplay(self.n_width_cells, self.n_heigth_cells, self.speed, i_session=0, n_sessions=0)


	# def pygame_exit(self):
	# 	self.pygamedisplay.exit_pygame()


	def reset_game(self, display, i_session, n_sessions):
		self.reward = 0
		self.score = 0
		self.head = Point(0, 0)
		self.snake = []
		self.direction = self.init_randow_snake()
		self.red_apple: Point = Point(0, 0)
		self.green_apple_1: Point = Point(0, 0)
		self.green_apple_2: Point = Point(0, 0)
		self.red_apple: Point = self.place_item()
		self.green_apple_1: Point = self.place_item()
		self.green_apple_2: Point = self.place_item()	
		if display:
			self.pygamedisplay = PygameDisplay(self.n_width_cells, self.n_heigth_cells, self.speed, i_session, n_sessions)
		print('[ Game reset ]')


	def play_step(self, action, display=True):

		self.set_direction_from_action(action)
		self.move_head(self.direction)
		self.snake.insert(0, self.head)

		# [ Check if Food or reduce snake size by the tail]
		if self.head in [self.red_apple, self.green_apple_1, self.green_apple_2]:
			if self.head == self.red_apple:
				self.reward = RED_APPLE_REWARD
				self.score -= 1
				self.red_apple = self.place_item()
				self.snake.pop()
				self.snake.pop()
				if self.score <= -1:
					if self.display:
						self.pygamedisplay.exit_pygame()
					return self.reward, self.get_current_state(), True, self.score
			elif self.head == self.green_apple_1:
				self.reward = GREEN_APPLE_REWARD
				self.score += 1
				self.green_apple_1 = self.place_item()
			else: 
				self.reward = GREEN_APPLE_REWARD
				self.score += 1
				self.green_apple_2 = self.place_item()
		else:
			self.reward = EMPTY_CELL_REWARD
			self.snake.pop()	

		# [ Check Collision / Game Over ]
		game_over = False
		if self.is_collision():
			game_over = True
			self.reward = HIT_WALL_REWARD
			if self.display:
				self.pygamedisplay.exit_pygame()
			return self.reward, self.get_current_state(), game_over, self.score

		# [ Update Display on Screen ]
		if display :
			self.pygamedisplay.update_display(self.score, self.snake, self.red_apple, self.green_apple_1, self.green_apple_2)

		new_state = self.get_current_state()
		# print('reward: ', self.reward, ' game_over: ', game_over, 'score:', self.score)
		# print(f'lenSnake: {len(self.snake)}, Score: {self.score}')
		return self.reward, new_state, game_over, self.score


	def set_direction_from_action(self, action):
		# print(f'actual direction: [ {self.direction} ]')
		if self.direction == Direction.LEFT: # 1
			if action == 'LEFT':
				self.direction = Direction.DOWN
			if action == 'RIGHT':
				self.direction = Direction.UP

		elif self.direction == Direction.UP: # 2
			if action == 'LEFT':
				self.direction = Direction.LEFT
			if action == 'RIGHT':
				self.direction = Direction.RIGHT

		elif self.direction == Direction.RIGHT: # 3
			if action == 'LEFT':
				self.direction = Direction.UP
			if action == 'RIGHT':
				self.direction = Direction.DOWN

		elif self.direction == Direction.DOWN: # 4
			if action == 'LEFT':
				self.direction = Direction.RIGHT
			if action == 'RIGHT':
				self.direction = Direction.LEFT
		# print(f'Action: {action}, new_direction: {self.direction}')
		print(self.direction.name)


	def init_randow_snake(self):
		x_head: int = random.randint(0, self.n_width_cells - 1)
		y_head: int = random.randint(0, self.n_heigth_cells - 1)
		self.head = Point(x_head, y_head)

		if x_head - 2 >= 0:
			self.snake = [
				self.head,
				Point(self.head.x - 1, self.head.y),
				Point(self.head.x - 2, self.head.y),
			]
			return Direction.RIGHT
		elif y_head - 2 >= 0:
			self.snake = [
				self.head,
				Point(self.head.x, self.head.y - 1),
				Point(self.head.x, self.head.y - 2),
			]
			return Direction.DOWN
		else:
			self.snake = [
				self.head,
				Point(self.head.x, self.head.y + 1),
				Point(self.head.x, self.head.y + 2),
			]

			return Direction.LEFT


	def place_item(self) -> Point :
		item = self.red_apple
		apples = []
		apples.append(self.red_apple)
		apples.append(self.green_apple_1)
		apples.append(self.green_apple_2)

		while item in self.snake or item in apples:
			print('[place_item] overlap: item is in apples or snake !')
			x = random.randint(0, self.n_width_cells - 1)
			y = random.randint(0, self.n_heigth_cells - 1)
			item = Point(x, y)

		return item


	def is_collision(self) -> bool :
		# [ Walls ]
		if self.head.x > self.n_width_cells -1  or self.head.x < 0 or self.head.y > self.n_heigth_cells -1 or self.head.y < 0:
			# print('❌ Collision Wall')
			return True
		# [ Itself ]
		if self.head in self.snake[1:]:
			# print(f'head:{self.head}, snake[1:]:{self.snake[1:]}, snake:{self.snake}')
			# print('❌ Collision Itself')
			return True
		return False


	def move_head(self, direction):
		x = self.head.x
		y = self.head.y
		if direction == Direction.RIGHT:
			x += 1
		elif direction == Direction.LEFT:
			x -= 1
		elif direction == Direction.DOWN:
			y += 1
		elif direction == Direction.UP:
			y -= 1
		self.head = Point(x, y)


	def get_current_state(self) -> dict:
		# [ create the map and the state]
		self.map = np.full((self.n_heigth_cells + 2, self.n_width_cells + 2), '0', dtype='<U1') # dtype: Unicode string de 1 char
		self.map[0, :] = 'W'
		self.map[-1, :] = 'W'
		self.map[:, 0] = 'W'
		self.map[:, -1] = 'W'
		for elem in self.snake:
			# print(f'elem: {elem}')
			x = int(elem.x) + 1
			y = int(elem.y) + 1
			# print(f'x: {x}  y: {y}')
			self.map[y, x] = 'S'
			# print(f'S: ({x}, {y})')
		head = self.snake[0]
		# print(f'head: {head}')
		
		self.map[int(head.y) + 1, int(head.x) + 1] = 'H'
		self.map[int(self.red_apple.y) + 1, int(self.red_apple.x) + 1] = 'R'
		self.map[int(self.green_apple_1.y) + 1, int(self.green_apple_1.x) + 1] = 'G'
		self.map[int(self.green_apple_2.y) + 1, int(self.green_apple_2.x) + 1] = 'G'
		
		# self.map[int(head.y) + 1, int(head.x) + 1] = '🐍'
		# self.map[int(self.red_apple.y) + 1, int(self.red_apple.x) + 1] = '🍎'
		# self.map[int(self.green_apple_1.y) + 1, int(self.green_apple_1.x) + 1] = '🍏'
		# self.map[int(self.green_apple_2.y) + 1, int(self.green_apple_2.x) + 1] = '🍏'
		
		# print(self.map)
		x_line = self.map[int(self.head.y) + 1, :]
		y_line = self.map[:, int(self.head.x) + 1]
		state = {
			'x': x_line,
			'y': y_line
		}
		# print(f'[ State ] :\n{state}')

		self.print_formated_current_state()
		return state



	def print_formated_current_state(self):
		x_head = int(self.head.x) + 1
		y_head = int(self.head.y) + 1
		# print(f'formated - head: ({x_head}, {y_head})')
		formated_map_str = []
		for y in range(self.n_heigth_cells + 2):
			line = ""
			for x in range(self.n_width_cells + 2):
				if x == x_head or y== y_head:
					line += self.map[y, x]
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
