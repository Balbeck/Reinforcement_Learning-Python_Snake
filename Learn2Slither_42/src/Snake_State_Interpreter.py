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
		pass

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
		
		direction = self._get_direction(env_state)
		i = self._get_head_index(env_state)

		if i.x >= len(env_state['x']) or i.y >= len(env_state['y']) or i.x < 0 or i.y < 0: 
			return (direction, True, True, True, False, False, False)

		# [ LEFT ]
		if direction == 1:
			# print('[ Direction ( 1 ) -> LEFT ]')
			l = env_state['y'][i.y + 1] # left from direction
			f = env_state['x'][i.x - 1] # front from direction
			r = env_state['y'][i.y - 1] # right from direction
			# print('From head, l: ', l, '   f: ', f, '   r: ', r)
			if l == 'W' or l == 'S' or l == 'R':
				is_danger_left = True
			if f == 'W' or f == 'S' or f == 'R':
				is_danger_front = True
			if r == 'W' or r == 'S' or r == 'R':
				is_danger_right = True
			if l == 'G':
				is_apple_left = True
			if f == 'G':
				is_apple_front = True
			if r == 'G':
				is_apple_right = True

		# [ UP ]
		if direction == 2:
			# print('[ Direction ( 2 ) -> UP ]')
			l = env_state['x'][i.x - 1] # left from direction
			f = env_state['y'][i.y - 1] # front from direction
			r = env_state['x'][i.x + 1] # right from direction
			# print('From head, l: ', l, '   f: ', f, '   r: ', r)
			if l == 'W' or l == 'S' or l == 'R':
				is_danger_left = True
			if f == 'W' or f == 'S' or f == 'R':
				is_danger_front = True
			if r == 'W' or r == 'S' or r == 'R':
				is_danger_right = True
			if l == 'G':
				is_apple_left = True
			if f == 'G':
				is_apple_front = True
			if r == 'G':
				is_apple_right = True

		# [ RIGHT ]
		if direction == 3:
			# print('[ Direction ( 3 ) -> RIGHT ]')
			l = env_state['y'][i.y - 1] # left from direction
			f = env_state['x'][i.x + 1] # front from direction
			r = env_state['y'][i.y + 1] # right from direction
			# print('From head, l: ', l, '   f: ', f, '   r: ', r)
			if l == 'W' or l == 'S' or l == 'R':
				is_danger_left = True
			if f == 'W' or f == 'S' or f == 'R':
				is_danger_front = True
			if r == 'W' or r == 'S' or r == 'R':
				is_danger_right = True
			if l == 'G':
				is_apple_left = True
			if f == 'G':
				is_apple_front = True
			if r == 'G':
				is_apple_right = True

		# [ DOWN ]
		if direction == 4:
			# print('[ Direction ( 4 ) -> DOWN ]')
			l = env_state['x'][i.x + 1] # left from direction
			f = env_state['y'][i.y + 1] # front from direction
			r = env_state['x'][i.x - 1] # right from direction
			# print('From head, l: ', l, '   f: ', f, '   r: ', r)
			if l == 'W' or l == 'S' or l == 'R':
				is_danger_left = True
			if f == 'W' or f == 'S' or f == 'R':
				is_danger_front = True
			if r == 'W' or r == 'S' or r == 'R':
				is_danger_right = True
			if l == 'G':
				is_apple_left = True
			if f == 'G':
				is_apple_front = True
			if r == 'G':
				is_apple_right = True

		# If you want to return a namedtupple State
		# state = State(direction, is_danger_left, is_danger_front, is_danger_right, is_apple_left, is_apple_front, is_apple_right)
		# print(f'[ Final tupleNamed State ]\n {state}')

		# otherwise a Simple tuple
		state = (direction, is_danger_left, is_danger_front, is_danger_right, is_apple_left, is_apple_front, is_apple_right)
		return state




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



if __name__=='__main__':

	# [ TEST ]
	env_state: dict = {
		'x': ['W', '0', '0', '0', '0', '0', '0', '0', '0', '0', 'H', 'W'],
		'y': ['W', '0', '0', 'G', 'R', '0', '0', '0', 'H', 'S', '0', 'W']
	}
	print(f'[ Initial State Environment ]\n{env_state}')
	# state = (True, False, True, 'RIGHT')
	# print(f'state type: {type(state)}')
	# print(f'Values: {state}')

	# print(f'[raw_state]: \n{raw_state}')
	# print(f"Head Position ['y'][8]: {env_state['y'][8]}") # -> H
	# print(type(env_state))

	#State = namedtuple('State', 'direction, is_danger_left, is_danger_front, is_danger_right, is_apple_left, is_apple_front, is_apple_right')
	# current_state = State(1, True, False, False, True, False, False)
	# print(f"current_state: {current_state}")

	stateInterpreter = SnakeStateInterpreter()
	# stateInterpreter._get_head_index(env_state)
	# stateInterpreter._get_direction(env_state)
	state = stateInterpreter.transform_envState_into_stateParameters(env_state)
	print(f'[ Final Q State ]\n{state}')
