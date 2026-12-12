# Jeffrey Bolk
# 2026-12-12
# Color By Dots

# Program was built and tested on a Windows 11 machine
# This program is built and run using a Python Virtual Environment

# Many more features can be implemented including color by different shapes,
# brush strokes, and custom image upload.

# Based on initial structure: https://www.pygame.org/docs/
# Many resources were used in the developments of this program. Sources are as follows:
# No AI was used. Only the library documentation and StackOverflow
# pygame: Official pygame documentation
# pygame_widgets: Official pygame_widgets documentation
# Image loading and saving: StackOverflow
# Colors: https://coolors.co/
# Images: https://unsplash.com/

# Import libraries
import os
import pygame # pip install
import random
import pygame_widgets # pip install
from pygame_widgets.textbox import TextBox
from pygame_widgets.combobox import ComboBox

# pygame setup
pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((1280, 720)) # Set resolution
clock = pygame.time.Clock()
running = True
dt = 0

# Uploading images source: https://stackoverflow.com/questions/10377998/how-can-i-iterate-over-files-in-a-given-directory
# Background image insertion source: https://stackoverflow.com/questions/28005641/how-to-add-a-background-image-into-pygame

# List of template images
bgi_list = []
for file in os.listdir("./images"):
    bgi_list.append(f'./images/{file}') # Check file ending
image = (bgi_list[random.randrange(len(bgi_list))]) # Set random background image
bgi = pygame.image.load(image)

# Text array. All text in application
texts = [[pygame.font.SysFont("Times New Roman", 18, bold=True)
                    .render("Select color name", True, "black"), (780, 30)],
                [pygame.font.SysFont("Times New Roman", 18, bold=True)
                    .render("Select dot weight", True, "black"), (950, 30)],
                [pygame.font.SysFont("Times New Roman", 18, bold=True)
                .render("Press 'S' to save canvas", True, "black"), (780, 150)],
                [pygame.font.SysFont("Times New Roman", 18, bold=True)
                    .render("Press 'X' to exit", True, "black"), (780, 200)],
                [pygame.font.SysFont("Times New Roman", 24, bold=True)
                    .render("Welcome to Dot Color!", True, "black"), (780, 370)],
                [pygame.font.SysFont("Times New Roman", 20, bold=False)
                    .render("To start:", True, "black"), (780, 400)],
                [pygame.font.SysFont("Times New Roman", 20, bold=False)
                    .render("1. Type in a color and hit Enter", True, "black"), (780, 425)],
                [pygame.font.SysFont("Times New Roman", 20, bold=False)
                    .render("2. Type in a dot weight and hit Enter", True, "black"), (780, 450)],
                [pygame.font.SysFont("Times New Roman", 20, bold=False)
                    .render("3. Start adding dots to the canvas", True, "black"), (780, 475)],
                [pygame.font.SysFont("Times New Roman", 20, bold=False)
                    .render("4. When finished, hit 'S' to save the canvas", True, "black"), (780, 500)]]

# Color and Radius selection variables
chosen_color = "black"
chosen_radius = 12
dots = []

# Converts string to int for radius text box
def toIntConvert(x):
    try:
        x = int(x)
        return x
    except ValueError:
        print("Value could not parse")    
        return chosen_radius
    
# Assign Color ComboBox
def submitColor():
    global chosen_color 
    for color in pygame.colordict.THECOLORS:
        if (color_selection.getText().lower() == color):
            chosen_color = color_selection.getText().lower()
            color_selection.textBar.colour=chosen_color

# Assign Radius Textbox
def submitRadius():
    global chosen_radius 
    print(type(radius_selection.getText()))
    print(int(radius_selection.getText()))
    if (toIntConvert(radius_selection.getText()) > 0 and toIntConvert(radius_selection.getText()) <= 50):
        chosen_radius = toIntConvert(radius_selection.getText())


# GUI color and radius selection
color_selection = ComboBox(screen, 780, 50, 150,50, pygame.colordict.THECOLORS,
    font=pygame.font.SysFont("Times New Roman", 12),
    borderColor="black", textColor="grey", 
    onSubmit=submitColor, radius=2, borderThickness=2, color="white", 
    placeholderText="Start typing", maxResults=6)

radius_selection = TextBox(screen, 950, 50, 50,50,
    font=pygame.font.SysFont("Times New Roman", 12),
    borderColor="black", textColor="grey", 
    onSubmit=submitRadius, radius=2, borderThickness=2, color="white", placeholderText="ie. 20")

# Init structure
image_holder = pygame.Rect(0, 0, 720, 720) # The canvas
desc_holder = pygame.Rect(720, 360, 720, 360) # Text holder
nav_holder = pygame.Rect(720, 0, 1280-720, 360) # navigation and UI elements
nav_radius_border = pygame.Rect(1100, 45, 100, 100) # radius box element
nav_radius_solid = pygame.Rect(1101, 46, 98, 98) # radius box element
dots.append([chosen_color, (1150, 95), chosen_radius]) # Navigation radius element

# Application start
while running:
    # Draw GUI elements
    pygame.draw.rect(screen, "black", image_holder)
    pygame.draw.rect(screen, (251, 254, 249), nav_holder)
    pygame.draw.rect(screen, "black", nav_radius_border)
    pygame.draw.rect(screen, "white", nav_radius_solid)
    pygame.draw.rect(screen, (240, 248, 255), desc_holder)

    # Render and draw text
    for text in texts:
        screen.blit(text[0], text[1])

    # Set the background image
    screen.blit(bgi, (0,0)) 

    # Event listener
    events = pygame.event.get()
    for event in events:
        # End loop
        if event.type == pygame.QUIT:
            running = False
        # If user click on canvas
        if event.type == pygame.MOUSEBUTTONDOWN:
            if image_holder.collidepoint(event.pos):
                dots.append([chosen_color, event.pos, chosen_radius])
    # ComboBox and TextBox updates
    pygame_widgets.update(events)

    # Canvas Draw Update
    for circle in dots:
        pygame.draw.circle(screen, circle[0], circle[1], circle[2])

    # Save canvas as screenshot (see Explorer)
    if pygame.key.get_pressed()[pygame.K_s]:
        pygame.image.save(screen, "myImage.png")

    # flip() the display to put your work on screen
    pygame.display.flip()

    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    # dt = clock.tick(60) / 1000
    dt = clock.tick(60) / 1000
# Application quit
pygame.quit()