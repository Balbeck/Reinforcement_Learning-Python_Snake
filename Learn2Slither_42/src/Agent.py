import random
import numpy as np
# from SnakeAI import SnakeAI
from SnakeBoard import SnakeBoard
# from Snake_State_Interpreter import SnakeStateInterpreter
# from Snake_State_Interpreter_2 import SnakeStateInterpreter
# from Snake_State_Interpreter_3 import SnakeStateInterpreter
# from Snake_State_Interpreter_4 import SnakeStateInterpreter
from Snake_State_Interpreter_5 import SnakeStateInterpreter
import time
import pickle
import os

class Agent():
	def __init__(self, display):
		self.display = display
		# self.game = SnakeBoard(20, 20, display)
		self.game = SnakeBoard(10, 10, display)
		self.env_state = self.game.get_current_state()
		self.interpreter = SnakeStateInterpreter()
		self.state = self.interpreter.transform_envState_into_stateParameters(self.env_state)
		# print(self.state)
		self.new_state = None

		self.reward = 0.0
		self.game_over = False
		self.score = 0
		self.score_max = 0
		self.step_number = 0

		self.Q_table = {}
		self.n_actions = 3 # left, front, right
		self.actions = ['LEFT', 'FRONT', 'RIGHT']

		# [ Exploration vs Exploitation ]
		self.interpreter_name = '5i'
		self.epsilon = 0.0 # exploit vs explore
		self.n_sessions = 50

		# # [ options train model ]
		# self.load_model = False
		# self.exploit = '' # si epsilon == 0 exploit = 'EXP_' !!!
		self.compute_Q_table = True

		# [ options test model ]
		self.load_model = True
		self.filename_to_load = 'models/EXP_5i_50ses_43Score_sta224_0+_eps0.0.pkl.npz'
		self.exploit = 'EXP_' # si epsilon != 0 exploit = '' !!!
		# self.compute_Q_table = False

		self.save_training = True
		# self.save_training = False

		self.alpha = 0.1 # learning_rate
		self.gamma = 0.9 # poid score futur

		self.speed = 0
		if display:
			self.speed = 0.03
		self.n_not_explored = 0



	def start_training(self):
		# self.load_q_table()

		if self.load_model:
			self.Q_table = self.load_q_table_numpy(self.filename_to_load)

		n_break = 0
		for i in range(self.n_sessions):
			print(f'[ 📉 Session 📈 ]: [ {i} ]')
			if i > 0 :
				# self.game.reset_game(display=True)
				self.game.reset_game(display=self.display, i_session=i, n_sessions=self.n_sessions)
				self.env_state = self.game.get_current_state()
				try:
					self.state = self.interpreter.transform_envState_into_stateParameters(self.env_state)
				except Exception as e:
					print(f' ❌ [ Interpretor Error ]: ', e)
					print(self.env_state)


			self.game_over = False
			self.step_number = 0

			while not self.game_over:
				print('step: [ ', self.step_number, ' ]')
				if self.step_number > 10000:
					n_break += 1
					break

				# - 1 - [ Choose an action depending on state ]
				# action = random.choice(self.actions)
				action_id = self.choose_action(self.state)
				action_str = self.actions[action_id]

				self.reward, next_state, self.game_over, self.score = self.game.play_step(action_str, self.display)
				# print('reward:', self.reward, '  game_over:', self.game_over, '  score:', self.score)
				if not self.game_over:
					try:
						self.new_state = self.interpreter.transform_envState_into_stateParameters(next_state)
					except Exception as e:
						print(f' ❌ [ Interpretor Error ]: ', e)
						print(self.env_state)

				if self.game_over:
					if self.score > self.score_max:
						self.score_max = self.score
				if self.compute_Q_table:
					print(' 🌱 [ maj q table ]')
					self.update_Q_table(self.state, action_id, self.reward, self.new_state)				
				# print(f'{self.state}: {self.Q_table[self.state]}')
				self.state = self.new_state

				self.step_number += 1
				time.sleep(self.speed)
			# self.game.pygame_exit()
			

		# print(self.Q_table)
		print(f'Q_table_len: {len(self.Q_table)},  score_max: {self.score_max}')
		print(f'n_not_explore: {self.n_not_explored}')
		print(f'n_break > 10000: ( {n_break} )')

		if self.save_training:
			self.save_model()
		


	def update_Q_table(self, state, action_id, reward, next_state):
		self.init_Q_table_state_if_empty(state)
		self.init_Q_table_state_if_empty(next_state)

		best_next_Q_Value = max(self.Q_table[next_state])
		current_Q_Value = max(self.Q_table[state])
		self.Q_table[state][action_id] = current_Q_Value + self.alpha * (
			reward + self.gamma * best_next_Q_Value - current_Q_Value
		)




	def choose_action(self, state):
		self.init_Q_table_state_if_empty(state)
		if random.random() < self.epsilon: # [ Exploration ]
			# print('[ Exploration 🏄🏼‍♂️ ]')
			# action = random.choice(self.actions)
			# action_id = random.randint(0, 2)
			action_id = self.get_not_explored_action(state)
		else: # [ Exploitation / Q-Table Action ]
			# print(f'[ Exploitation 👷🏼‍♂️ ]')
			action_id = self.Q_table[state].index(max(self.Q_table[state]))
			# action = self.actions[action_id]

		# print(f'[choose_action]: -> ( {action_id} )')
		return action_id
			
	def get_not_explored_action(self, state):
		Q_values = self.Q_table[state]
		for i in range(self.n_actions):
			if Q_values[i] == 0:
				self.n_not_explored += 1
				return i
		return random.randint(0, 2)

	def init_Q_table_state_if_empty(self, state):
		if state not in self.Q_table:
			self.Q_table[state] = [0.0] * self.n_actions




	def save_model(self):
		filename = f'{self.exploit}{self.interpreter_name}_{self.n_sessions}ses_{self.score_max}Score_sta{len(self.Q_table)}_{self.n_not_explored}+_eps{self.epsilon}.pkl'
		print(f' 💾 [ Save ] {filename}')
		# path = 'models/'
		# with open(f'{path} + {filename}', "wb") as f:
		# 	pickle.dump(self.Q_table, f)
		model_dir="models"
		# filename="q_table.npz"
	
		# filename = 'testSave.tst'

		if not os.path.exists(model_dir):
			os.makedirs(model_dir)
		file_path = os.path.join(model_dir, filename)
		# with open(file_path, "wb") as f:
			# pickle.dump(self.Q_table, f)
			
		self.save_q_table_numpy(self.Q_table, file_path)

	
	def load_q_table(self, filename):
		path = 'models/'

		if os.path.exists(filename):
			with open(f'{path} + {filename}', "rb") as f:
				self.Q_table = pickle.load(f)
				print(f' ✅ [ Model Loaded ] ')
		else:
			self.Q_table = {}
			print(f' ❌ [ Model not Loaded ] ')






	def save_q_table_numpy(self, Q_table, filename):
		states = []
		q_values = []

		for state, q in Q_table.items():
			states.append(self.encode_state(state))
			q_values.append(q)

		states = np.array(states)
		q_values = np.array(q_values)

		np.savez(filename, states=states, q_values=q_values)

	def load_q_table_numpy(self, filename):
		data = np.load(filename)

		states = data["states"]
		q_values = data["q_values"]

		Q_table = {}

		for i in range(len(states)):
			state = tuple(states[i])
			Q_table[state] = q_values[i].tolist()

		return Q_table

	def encode_state(self, state):
		return np.array(state, dtype=int)



# # # # # # # # [ I d e e ] # # # # # # # # # # # # # #
# #
# #	game = SnakeAI()
# #	game_over = False
# #	while not game_over:
# #		game_over, new_state, reward_last_state = play_next_step(action)
# #		-> Implementer la logique pour traiter les info et return la next 'action'
# #
# # # # # # # # # # # # # # # # # # # # # # # # # # # # 

# class AgentSnakeAI:
# 	def __init__(self):
# 		# [ Q_Table ]
# 		self.actions = ["STRAIGHT", "LEFT", "RIGHT"]
# 		self.n_actions = len(self.actions)
# 		self.Q = {} # Q_Table ! dict ->  state : np.array

# 		# [ Actions ]
# 		self.epsilon = 0.1 # Exploration vs Exploitation
# 		self.alpha_lr = 0.01 # learning_rate
# 		self.gamma = 0.9 # discount_factor - P/r poid futur rewards

# 	def get_Q_Values(self, state):
# 		if state not in self.Q:
# 			self.Q[state] = np.zeros(self.n_actions)
# 		return self.Q[state]

# 	def choose_an_action(self, state):
# 		q_values = self.get_Q_Values(state)

# 		if np.random.rand() < self.epsilon:
# 			# [ Exploration ]
# 			return np.random.randint(self.n_possible_actions)
# 		else:
# 			# [ Exploitation ]
# 			return np.argmax(q_values)


# # Quel action choisir dans chaque Etat pour Maximiser la recompense future 

# alpha = 0.9 # learning_rate

# # gamma: reward discount in long term or short 
# # discount factor 1 == futur aussi important que present
# # 0 == seul le plus proche compte  
# gamma = 0.9

# epsilon = 1 
# # 1 == full search -> exploration (0 data)
# # 0 == full action -> exploitation (peut baisser avec + datas)

# # mecanisme pour reduire lexploration a travers le temps 
# epsilon_decay = 0.995
# mini_epsilon = 0.01 # so only 1 % explorartion
# max_steps = 100 # nbr of steps with no reward (+ or -) 

# # ( how many state possible * how many action per state (4 up, right, down, left)-> 3 in reality left, straigth, right )
# q_table = np.zeros( (n_possible_state, n_possible_action) )

# def choose_actions(state):
# 	if random.uniform(a:0, b:0) < epsilon:
# 		return action_space.sample()
# 	else:
# 		return np.argmax(q_table[state, :])
	
# 	for epsilon in range(num_epochs):
# 		reset_env()

# 		done = False
# 		for step in range(max_steps):
# 			action = choose_action(state)	

# 			next_step, reward, done = play_step(action)


# 			# update Q-Table
# 			old_value = q_table[state, action]
# 			next_max = np.max(q_table[next_step, :])

# 			#update + compute
# 			q_table[state, action] = (1 - alpha) * old_value + alpha * (reward + gamma * next_max)
# 			state = next_state

# 			if done:
# 				break
# 		epsilon = max(mini_epsilon, epsilon + epsilon_decay)

# for epoch in range(5):
# 	state = reset_game()
# 	done = False
# 	print('epoch:',epoch)

# 	for step in range(max_steps):
# 		game_render()
# 		action = np.argmax(q_table[state, :])
# 		next_state, reward, done = play_step(action)
# 		state = next_state

# 		if done:
# 			print(f'Finished epoch {epoch} with reward {reward}')
# 			break