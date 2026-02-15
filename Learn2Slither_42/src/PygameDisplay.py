import pygame		
from collections import namedtuple


BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)


Point = namedtuple('Point', 'x, y')


class PygameDisplay():
	def __init__(self, cell_width=10, cell_heigth=10, speed=5, i_session=1, n_sessions=''):
		# [ Configurable Params ]
		self.block_size = 40
		self.speed = speed


		# print(f' 🧑‍🎨 [Pygane display] init...')
		self.width = self.block_size * cell_width
		self.heigth = self.block_size * cell_heigth
		self.screen = (self.width, self.heigth) # tuple for pygame.display

		# [ Init pygame ]
		pygame.init()
		self.screen = pygame.display.set_mode( self.screen )
		pygame.display.set_caption(f'[ 🐍 42 SnakeAI 🤖 ]  -  {i_session} / {n_sessions}')
		self.font = pygame.font.SysFont('arial', 20)
		# self.clock = pygame.time.Clock()

		# [ Game Elements - score, head, snake, food ]
		self.score = 0
		self.head: Point = Point(0,0)
		self.snake = []
		self.red_apple: Point = Point(0, 0)
		self.green_apple_1: Point = Point(0, 0)
		self.green_apple_2: Point = Point(0, 0)
		# print(f' 🧑‍🎨 [Pygane display]... well inited')

	def update_display(self, score, snake, red, green_1, green_2):
		self.score = score
		self.head = snake[0]
		self.snake = snake
		self.red_apple = red
		self.green_apple_1 = green_1
		self.green_apple_2 = green_2
		# print(f' 🧑‍🎨 [Update display] head: {self.head}')
		self.display_screen_with_elements()

	def display_screen_with_elements(self):
		self.process_events()
		self.screen.fill(BLACK)
		for pt in self.snake:
			pygame.draw.rect(self.screen, BLUE, pygame.Rect(pt.x * self.block_size, pt.y * self.block_size, self.block_size, self.block_size))
		pygame.draw.rect(self.screen, WHITE, pygame.Rect(self.head.x * self.block_size, self.head.y * self.block_size, self.block_size, self.block_size))
		pygame.draw.circle(self.screen, RED, (self.red_apple.x * self.block_size + self.block_size // 2, self.red_apple.y * self.block_size + self.block_size // 2), self.block_size // 2)
		pygame.draw.circle(self.screen, GREEN, (self.green_apple_1.x * self.block_size + self.block_size // 2, self.green_apple_1.y * self.block_size + self.block_size // 2), self.block_size // 2)
		pygame.draw.circle(self.screen, GREEN, (self.green_apple_2.x * self.block_size + self.block_size // 2, self.green_apple_2.y * self.block_size + self.block_size // 2), self.block_size // 2)

		text = self.font.render("Score: " + str(self.score), True, WHITE)
		self.screen.blit(text, [0, 0])
		pygame.display.flip()

		# self.clock.tick(self.speed)
		
	def process_events(self):
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				self.exit_pygame()
				exit()

	def exit_pygame(self):
		pygame.quit()

	def change_speed(self, new_speed):
		pass
	def increase_speed(self):
		pass
	def decrease_speed(self):
		pass

	