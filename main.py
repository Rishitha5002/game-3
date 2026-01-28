import os, pygame, time, random, sys

class constants:                                                         
    SCREEN_SIZE = 512
    SIDE_TILES = 4
    IMAGE_SIZE = SCREEN_SIZE // SIDE_TILES
    TOTAL_TILES = 16
    MARGIN = 4
    BOX_NAME = 'Memory Match'
    CURRENT_LOCATION = os.getcwd()
    CARD_ICON = os.path.join(CURRENT_LOCATION, r'Images\Card\image.png')
    IMAGES_DIRECTORY = os.path.join(CURRENT_LOCATION, r'Images\Secret')
    GAME_NAME_IMAGE = os.path.join(CURRENT_LOCATION, r'Images\Background\image.png')
    GAME_BACKGROUND_IMAGE = os.path.join(CURRENT_LOCATION, r'Images\Thumbnail\image.png')
    THUMBNAIL_ICON_DIRECTORY = os.path.join(CURRENT_LOCATION, r'Images\Thumbnail\image.png')
    SOUND_CORRECT = os.path.join(CURRENT_LOCATION, r'Sounds\correct.wav.mp3')
    SOUND_WRONG = os.path.join(CURRENT_LOCATION, r'Sounds\wrong.wav.mp3')
    IMAGES = [image for image in os.listdir(IMAGES_DIRECTORY) if image[-3:].lower() == 'png']

    FACTS = {
        '1.png': "A Trojan disguises itself as a harmless file to trick users into installing malware.",
        '2.png': "Phishing tricks users into giving sensitive info through fake messages or websites.",
        '3.png': "A worm spreads itself through networks, exploiting vulnerabilities without user help.",
        '4.png': "SQL injection lets attackers manipulate database queries and steal data.",
        '5.png': "Ransomware locks your files and demands money to unlock them.",
        '6.png': "Brute force attacks guess passwords until they find the correct one.",
        '7.png': "Cross-Site Scripting (XSS) allows hackers to inject malicious scripts into websites.",
        '8.png': "Your IP address can reveal your location and online activities if not protected.",
    }

class Button:
    def __init__(self, text, x, y, width, height, color, hover_color):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.hover_color = hover_color
        self.font = pygame.font.SysFont(None, 36)

    def draw(self, screen):
        mouse = pygame.mouse.get_pos()
        pygame.draw.rect(screen, self.hover_color if self.rect.collidepoint(mouse) else self.color, self.rect)
        text_surface = self.font.render(self.text, True, (255, 255, 255))
        screen.blit(text_surface, (self.rect.x + (self.rect.width - text_surface.get_width()) // 2,
                                   self.rect.y + (self.rect.height - text_surface.get_height()) // 2))

    def is_clicked(self, event):
        return event.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(event.pos)

def start_screen(screen):
    start_btn = Button("Start Game", 156, 220, 200, 60, (0, 120, 200), (0, 180, 255))
    bg = pygame.image.load(constants.GAME_NAME_IMAGE)
    while True:
        screen.blit(pygame.transform.scale(bg, (constants.SCREEN_SIZE, constants.SCREEN_SIZE)), (0, 0))
        start_btn.draw(screen)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if start_btn.is_clicked(event):
                return

def game_over_screen(screen):
    restart_btn = Button("Restart", 156, 200, 200, 60, (0, 120, 0), (0, 180, 0))
    quit_btn = Button("Quit", 156, 280, 200, 60, (120, 0, 0), (180, 0, 0))
    font = pygame.font.SysFont(None, 48)
    while True:
        screen.fill((0, 0, 0))
        text = font.render("Game Over!", True, (255, 255, 255))
        screen.blit(text, ((constants.SCREEN_SIZE - text.get_width()) // 2, 120))
        restart_btn.draw(screen)
        quit_btn.draw(screen)
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if restart_btn.is_clicked(event):
                return True
            if quit_btn.is_clicked(event):
                pygame.quit()
                sys.exit()

def available_image():
    return [key for key, value in welcome_screen.image_count.items() if value < 2]

def find_selected(mouse_x, mouse_y):
    row = mouse_y // constants.IMAGE_SIZE
    column = mouse_x // constants.IMAGE_SIZE
    return row * constants.SIDE_TILES + column

class welcome_screen:
    pass

class Image:
    def __init__(self, index):
        self.index = index
        self.row = index // constants.SIDE_TILES
        self.column = index % constants.SIDE_TILES
        self.name = random.choice(available_image())
        self.path = os.path.join(constants.IMAGES_DIRECTORY, self.name)
        self.image = pygame.image.load(self.path)
        self.image = pygame.transform.scale(self.image, (constants.IMAGE_SIZE - 2 * constants.MARGIN, constants.IMAGE_SIZE - 2 * constants.MARGIN))
        self.Box = pygame.image.load(constants.CARD_ICON)
        self.Box = pygame.transform.scale(self.Box, (constants.IMAGE_SIZE - 2 * constants.MARGIN, constants.IMAGE_SIZE - 2 * constants.MARGIN))
        self.skip = False
        welcome_screen.image_count[self.name] += 1

def show_fact(screen, fact_text):
    font = pygame.font.SysFont(None, 24)
    box_width, box_height = 480, 100
    box_x = (constants.SCREEN_SIZE - box_width) // 2
    box_y = (constants.SCREEN_SIZE - box_height) // 2

    pygame.draw.rect(screen, (0, 0, 0), (box_x, box_y, box_width, box_height))
    pygame.draw.rect(screen, (255, 255, 255), (box_x, box_y, box_width, box_height), 2)

    wrapped_text = []
    words = fact_text.split(' ')
    line = ""
    for word in words:
        if font.size(line + word)[0] < box_width - 20:
            line += word + " "
        else:
            wrapped_text.append(line)
            line = word + " "
    wrapped_text.append(line)

    for i, line in enumerate(wrapped_text):
        text_surface = font.render(line.strip(), True, (255, 255, 255))
        screen.blit(text_surface, (box_x + 10, box_y + 10 + i * 24))

    pygame.display.flip()
    time.sleep(6)

def run_game():       
    pygame.init()
    pygame.display.set_caption(constants.BOX_NAME)
    screen = pygame.display.set_mode((constants.SCREEN_SIZE, constants.SCREEN_SIZE))
    pygame.display.set_icon(pygame.image.load(constants.THUMBNAIL_ICON_DIRECTORY))
    screen.blit(pygame.transform.scale(
        pygame.image.load(constants.GAME_BACKGROUND_IMAGE),
        (constants.SCREEN_SIZE, constants.SCREEN_SIZE)), (0, 0))
    pygame.display.flip()

    welcome_screen.screen = screen
    welcome_screen.image_count = dict((keys, 0) for keys in constants.IMAGES)

    correct_sound = pygame.mixer.Sound(constants.SOUND_CORRECT)
    wrong_sound = pygame.mixer.Sound(constants.SOUND_WRONG)

    Image_tile = [Image(index) for index in range(0, constants.TOTAL_TILES)]
    current_images = []
    game_over = 0
    running = True

    while running:
        welcome_screen.screen.blit(pygame.transform.scale(
            pygame.image.load(constants.GAME_BACKGROUND_IMAGE),
            (constants.SCREEN_SIZE, constants.SCREEN_SIZE)
        ), (0, 0))

        for event in pygame.event.get():  
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                    pygame.quit()
                    quit()
            if event.type == pygame.MOUSEBUTTONDOWN:        
                mouse_x, mouse_y = pygame.mouse.get_pos()
                image_select = find_selected(mouse_x, mouse_y)
                if image_select not in current_images and not Image_tile[image_select].skip:
                    current_images.append(image_select)
                if len(current_images) > 2:
                    current_images = current_images[1:]

        for index, tile in enumerate(Image_tile):
            image_index = tile.image if index in current_images else tile.Box
            if not tile.skip:
                welcome_screen.screen.blit(image_index, (
                    tile.column * constants.IMAGE_SIZE + constants.MARGIN,
                    tile.row * constants.IMAGE_SIZE + constants.MARGIN
                ))

        pygame.display.flip()

        if len(current_images) == 2:
            image_id_1, image_id_2 = current_images
            if Image_tile[image_id_1].name == Image_tile[image_id_2].name:
                correct_sound.play()
                Image_tile[image_id_1].skip = True
                Image_tile[image_id_2].skip = True
                game_over += 1

                # 🧠 Show fact
                fact_text = constants.FACTS.get(Image_tile[image_id_1].name, "No fact available.")
                show_fact(screen, fact_text)

                current_images = []
            else:
                wrong_sound.play()
                time.sleep(0.5)
                current_images = []

        if game_over == 8:
            time.sleep(1)
            if game_over_screen(welcome_screen.screen):
                return True
            else:
                return False

# Main game loop
while True:
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_SIZE, constants.SCREEN_SIZE))
    pygame.display.set_caption(constants.BOX_NAME)
    welcome_screen.screen = screen
    start_screen(screen)
    if not run_game():
        break
