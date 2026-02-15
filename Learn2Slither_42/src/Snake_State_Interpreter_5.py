"""
					* * * [ I N T E R P R E T E R ] * * *
The Goal of this interpreter is to transform State provided by the Environment (Board game)
into a Model State with State parameters
in order to fill the Q_table with Q-values
calculation based on reward after a specific action taken in a specific State
"""

from collections import namedtuple
# import numpy as np


# Create a Tuple with the name 'State' to store our formated State
State = namedtuple('State', 'direction, is_danger_left, is_danger_front, is_danger_right, is_apple_left, is_apple_front, is_apple_right')
Point = namedtuple('Point', 'x, y')

class SnakeStateInterpreter():
	def __init__(self):
		self.is_reachable_apple_left = False
		self.is_reachable_apple_right = False
		self.is_reachable_apple_up = False
		self.is_reachable_apple_down = False

	"""env_state type dict:
	i.e:
	env_state = [
		'x': ['W', '0', '0', '0', '0', '0', '0', '0', '0', '0', 'H', 'W'],
		'y': ['W', '0', '0', 'G', 'R', '0', '0', '0', 'H', 'S', '0', 'W'],
	]
	"""

	def transform_envState_into_stateParameters(self, env_state: dict) -> tuple:

		""" What to handle / transform:
		[ direction ]:
		according head 'H' ans first elem of body 'S'
		we will deduce direction
			* direction: str = 1 | 2 | 3 | 4
			( 1: 'LEFT', 2: 'UP', 3: 'RIGHT', 4: 'DOWN' ) 

		[ Dangers - Negative Rewards ]:
		Wall 'W', body 'S', red Apple 'R', nothing '0'
		the distinction in between level of danger is made by the level of rewards reflected in the Q_value associated a the specific state
			* is_danger_left: bool
			* is_danger_front: bool
			* is_danger_right: bool
		
		[ Apples - Positif Rewards ]:
		Green Apple 'G'
			* is_apple_left: bool
			* is_apple_front: bool
			* is_apple_right: bool

		[ Bonus - Param Long ]:
			If there is a Green Apple 'G' in a direction
			With only empty cells '0' in between head 'H' and green Apple 'G'
			with at least one '0' in between 'H' and 'G' 
				* can_see_apple_left: bool
				* can_see_apple_front: bool
				* can_see_apple_right: bool

		"""

		direction: int = 1
		is_danger_left: bool = False
		is_danger_front: bool = False
		is_danger_right: bool = False
		is_apple_left: bool = False
		is_apple_front: bool = False
		is_apple_right: bool = False

		# [ Params de detection supplementaires ]
		is_green_apple_direct_left: bool = False
		is_green_apple_direct_front: bool = False
		is_green_apple_direct_right: bool = False
		
		direction = self._get_direction(env_state)
		i = self._get_head_index(env_state)
		self.define_if_reachable_apples(env_state)

		# [ Si dans le new state la tete est dans un wall / final state - game over]
		if i.x >= len(env_state['x']) or i.y >= len(env_state['y']) or i.x < 0 or i.y < 0: 
			return (direction, True, True, True, False, False, False)

		# if i.x >= len(env_state['x']):
		# 	i.x = i.x - 1 
		# if i.y >= len(env_state['y']):
		# 	i.y = i.y - 1
		# if i.x <= 0:
		# 	i.x = i.x + 1
		# if i.y <= 0: 
		# 	i.y = i.y + 1

		# print('x: ', env_state['x'])
		# print('[x][0]: ', env_state['x'][0])
		# print('y: ', env_state['y'])
		# if 'H' in env_state['x']:
		# 	print('H in env_state[x]')


		

		# [ LEFT ]
		if direction == 1:
			# print('[ Direction ( 1 ) -> LEFT ]')
			if self.is_reachable_apple_down:
				is_apple_left = True
			if self.is_reachable_apple_left:
				is_apple_front = True
			if self.is_reachable_apple_up:
				is_apple_right = True
		
			l = env_state['y'][i.y + 1] # left from direction
			f = env_state['x'][i.x - 1] # front from direction
			r = env_state['y'][i.y - 1] # right from direction
			# print('From head, l: ', l, '   f: ', f, '   r: ', r)
			if l == 'W' or l == 'S':
				is_danger_left = True
			if f == 'W' or f == 'S':
				is_danger_front = True
			if r == 'W' or r == 'S':
				is_danger_right = True


		# [ UP ]
		if direction == 2:
			# print('[ Direction ( 2 ) -> UP ]')
			if self.is_reachable_apple_left:
				is_apple_left = True
			if self.is_reachable_apple_up:
				is_apple_front = True
			if self.is_reachable_apple_right:
				is_apple_right = True

			l = env_state['x'][i.x - 1] # left from direction
			f = env_state['y'][i.y - 1] # front from direction
			r = env_state['x'][i.x + 1] # right from direction
			# print('From head, l: ', l, '   f: ', f, '   r: ', r)
			if l == 'W' or l == 'S':
				is_danger_left = True
			if f == 'W' or f == 'S':
				is_danger_front = True
			if r == 'W' or r == 'S':
				is_danger_right = True

		# [ RIGHT ]
		if direction == 3:
			# print('[ Direction ( 3 ) -> RIGHT ]')
			if self.is_reachable_apple_up:
				is_apple_left = True
			if self.is_reachable_apple_right:
				is_apple_front = True
			if self.is_reachable_apple_down:
				is_apple_right = True

			l = env_state['y'][i.y - 1] # left from direction
			f = env_state['x'][i.x + 1] # front from direction
			r = env_state['y'][i.y + 1] # right from direction
			# print('From head, l: ', l, '   f: ', f, '   r: ', r)
			if l == 'W' or l == 'S':
				is_danger_left = True
			if f == 'W' or f == 'S':
				is_danger_front = True
			if r == 'W' or r == 'S':
				is_danger_right = True

		# [ DOWN ]
		if direction == 4:
			# print('[ Direction ( 4 ) -> DOWN ]')
			if self.is_reachable_apple_right:
				is_apple_left = True
			if self.is_reachable_apple_down:
				is_apple_front = True
			if self.is_reachable_apple_left:
				is_apple_right = True

			l = env_state['x'][i.x + 1] # left from direction
			f = env_state['y'][i.y + 1] # front from direction
			r = env_state['x'][i.x - 1] # right from direction
			# print('From head, l: ', l, '   f: ', f, '   r: ', r)
			if l == 'W' or l == 'S':
				is_danger_left = True
			if f == 'W' or f == 'S':
				is_danger_front = True
			if r == 'W' or r == 'S':
				is_danger_right = True

		if l == 'G':
			is_green_apple_direct_left = True
		if f == 'G':
			is_green_apple_direct_front = True
		if r == 'G':
			is_green_apple_direct_right = True


		state = (
			direction,
			is_green_apple_direct_left, is_green_apple_direct_front, is_green_apple_direct_right, 
			is_danger_left, is_danger_front, is_danger_right, 
			is_apple_left, is_apple_front, is_apple_right)
		return state


	def define_if_reachable_apples(self, env_state):
		x = env_state['x']
		y = env_state['y']

		self.is_reachable_apple_left = False
		self.is_reachable_apple_right = False
		self.is_reachable_apple_up = False
		self.is_reachable_apple_down = False

		# print(f'x: {x}')
		# print(f'y: {y}')
		if 'G' in x:
			a = 0
			while x[a] != 'H':
				if x[a] == 'G':
					self.is_reachable_apple_left = True
				elif self.is_reachable_apple_left == True:
					if x[a] == 'R' or x[a] == 'S':
						self.is_reachable_apple_left = False
				a += 1
			while x[a] != 'W':
				if x[a] == 'R' or x[a] == 'S':
					break
				if x[a] == 'G':
					self.is_reachable_apple_right = True
					break
				a += 1


		if 'G' in y:
			a = 0
			while y[a] != 'H':
				if y[a] == 'G':
					self.is_reachable_apple_up = True
				elif self.is_reachable_apple_up == True:
					if y[a] == 'R' or y[a] == 'S':
						self.is_reachable_apple_up = False
				a += 1
			while y[a] != 'W':
				if y[a] == 'R' or y[a] == 'S':
					break
				if y[a] == 'G':
					self.is_reachable_apple_down = True
					break
				a += 1

		# print(self.is_reachable_apple_left, self.is_reachable_apple_right)
		# print(self.is_reachable_apple_up, self.is_reachable_apple_down)


	def _get_head_index(self, env_state: dict) -> Point:
		x = 0
		y = 0
		for i in range(len(env_state['x'])):
			if env_state['x'][i] == 'H':
				x = i
		for i in range(len(env_state['y'])):
			if env_state['y'][i] == 'H':
				y = i

		# print(f"[ Head ]: x[{x}], y[{y}]") 
		return Point(x, y)


	def _get_direction(self, env_state: dict) -> int:
		direction = 1
		for i in range(len(env_state['x'])):
			if env_state['x'][i] == 'H':
				if env_state['x'][i - 1] == 'S' and env_state['x'][i + 1] != 'S':
					direction = 3 # RIGHT 
				if env_state['x'][i + 1] == 'S' and env_state['x'][i - 1] != 'S':
					direction = 1 # LEFT 

		for i in range(len(env_state['y'])):
			if env_state['y'][i] == 'H':
				if env_state['y'][i - 1] == 'S' and env_state['y'][i + 1] != 'S':
					direction = 4 # DOWN 
				if env_state['y'][i + 1] == 'S' and env_state['y'][i - 1] != 'S':
					direction = 2 # UP 

		# print(f'[ Direction ]: {direction}')
		return direction
