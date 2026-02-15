import sys
import pygame
from SnakeAI import SnakeAI
from Agent import Agent
from utils import print_welcome, print_byebye, print_choices, print_training

def play_simple_snake_game():
	game = SnakeAI()
	game_over = False
	while not game_over:
		game_over, score = game.play()
	print(f'Final Score {score}')

def train_an_agent():
	display = True
	# display = False
	agent = Agent(display)
	agent.start_training()


def main():
	print_welcome()

	if len(sys.argv) == 1:
		print_choices()

		while True:
			try:
				# answer = int(input('Enter your choice number: '))
				answer = 2
				if answer == 1:
					print(' 🐍 Play a Simple Snake Game')
					play_simple_snake_game()
					break
				elif answer == 2:
					print(f'Good choice Bro ! 🤖 Your will train an Agent to play Snake 🐍 for you !\n')
					print_training()
					train_an_agent()
					break
				elif answer == 3:
					print(' 🙋🏼‍♂️ Exit !')
					break
				else:
					print(f'Your choice: [ {answer} ]\n')
			except Exception as e:
				print('Error: Answer has to be 1, 2 or 3\n')
				print(e)
				break

	else:	
		print('No argument need - usage: \'python3 main.py\'')

	print_byebye()

	return
	


if __name__=='__main__':
	main()
