import pygame
import math
import copy

GRID_SIZE = 9
FRAMES_PER_SECOND = 60
SCREEN_HEIGHT = 720
SCREEN_WIDTH = 720
SQUARE_WIDTH = SCREEN_HEIGHT/GRID_SIZE


pygame.init()

game_over = False

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

running = True

clock = pygame.time.Clock()

text_image_factory = pygame.font.SysFont("timesnewroman", 40)

text_image = text_image_factory.render("5", True, "black")

displayed_numbers = [
    [2 , None, None, None, 3, None, None, 4, None],
    [None ,3, None, 6, None, None, None , None , None, 7],
    [None , None, 9, None, None, 7, 1, None , 8],
    [None , None, 4, None, 7, 2, None, None, None],
    [None ,2, 5, None , 8, 1, 9, None, None],
    [1 ,None, 3, None, None, 6, None, None, 5],
    [None ,None, None, None, 2, None, 4, None, None],
    [4 ,None, 6, 8, None, None, None, 7, None],
    [5,None, None, 9, None, None, 3, None, None],
]


starting_numbers = copy.deepcopy(displayed_numbers)

answer_key = [
    [2,5,7,1,3,8,6,4,9],
    [8,3,1,6,4,9,2,5,7],
    [6,4,9,2,5,7,1,3,8],
    [9,6,4,5,7,2,8,1,3],
    [7,2,5,3,8,1,9,6,4],
    [1,8,3,4,9,6,7,2,5],
    [3,1,8,7,2,5,4,9,6],
    [4,9,6,8,1,3,5,7,2],
    [5,7,2,9,6,4,3,8,1],
]

marked_red = []
for i in range(GRID_SIZE):
    marked_red.append([False] * GRID_SIZE)

print(marked_red)

def cheat():
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            displayed_numbers[j][i] = answer_key[j][i]

def draw_sudoku_square(x, y):
    sudoku_rect = pygame.Rect(x, y, SQUARE_WIDTH, SQUARE_WIDTH)
    pygame.draw.rect(screen, "black", sudoku_rect, 1)

def draw_highlighted_square(x, y):
    sudoku_rect = pygame.Rect(x, y, SQUARE_WIDTH, SQUARE_WIDTH)
    pygame.draw.rect(screen, "cadetblue", sudoku_rect, 3)

def draw_thicker_lines(x, y):
    sudoku_rect = pygame.Rect(x, y, SQUARE_WIDTH * 3, SQUARE_WIDTH * 3)
    pygame.draw.rect(screen, "black", sudoku_rect, 2)

def draw_win_screen():
     win_screen = pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
     pygame.draw.rect(screen, "white", win_screen)

     text_image = text_image_factory.render("You win", True, "black")
     text_image_rect = text_image.get_rect()
     text_image_rect.move_ip(SCREEN_WIDTH / 2 - text_image_rect.width / 2, SCREEN_HEIGHT / 2 - text_image_rect.height / 2 - 30)
     screen.blit(text_image, text_image_rect)

highlight_i = 0
highlight_j = 0



while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if not starting_numbers[highlight_j][highlight_i]:
                if event.key == pygame.K_1:
                    displayed_numbers[highlight_j][highlight_i] = 1
                    marked_red[highlight_j][highlight_i] = False
                if event.key == pygame.K_2:
                    displayed_numbers[highlight_j][highlight_i] = 2
                    marked_red[highlight_j][highlight_i] = False
                if event.key == pygame.K_3:
                    displayed_numbers[highlight_j][highlight_i] = 3
                    marked_red[highlight_j][highlight_i] = False
                if event.key == pygame.K_4:
                    displayed_numbers[highlight_j][highlight_i] = 4
                    marked_red[highlight_j][highlight_i] = False
                if event.key == pygame.K_5:
                    displayed_numbers[highlight_j][highlight_i] = 5
                if event.key == pygame.K_6:
                    displayed_numbers[highlight_j][highlight_i] = 6
                    marked_red[highlight_j][highlight_i] = False
                if event.key == pygame.K_7:
                    displayed_numbers[highlight_j][highlight_i] = 7
                    marked_red[highlight_j][highlight_i] = False
                if event.key == pygame.K_8:
                    displayed_numbers[highlight_j][highlight_i] = 8
                    marked_red[highlight_j][highlight_i] = False
                if event.key == pygame.K_9:
                    displayed_numbers[highlight_j][highlight_i] = 9
                    marked_red[highlight_j][highlight_i] = False
                if event.key == pygame.K_0:
                    cheat()
                if event.key == pygame.K_RETURN:
                    print("Check Answer")
                    answer_correct = True

                    for i in range(GRID_SIZE):
                        for j in range(GRID_SIZE):
                            if not displayed_numbers[j][i]== answer_key[j][i]:
                                answer_correct = False
                                marked_red[j][i] = True
                            else:
                                marked_red[j][i]= False



                    if answer_correct:
                        game_over = True
                    else:
                        print("wrong")


                if event.key == pygame.K_BACKSPACE:
                    displayed_numbers[highlight_j][highlight_i] = None
        if event.type == pygame.MOUSEBUTTONUP:
            print("mouse button released!")
            clicked_pos = pygame.mouse.get_pos()
            highlight_i, highlight_j = int(clicked_pos[0] // SQUARE_WIDTH), int(clicked_pos[1] // SQUARE_WIDTH)
        if event.type == pygame.MOUSEBUTTONDOWN:
            print("mouse button clicked!")



    screen.fill("white")


    for i in range(int(GRID_SIZE / 3)):
        for j in range(int(GRID_SIZE / 3)):
            draw_thicker_lines(i * SQUARE_WIDTH * 3, j * SQUARE_WIDTH * 3)


    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            # drawing the square
            if i == highlight_i and j == highlight_j:
                draw_highlighted_square(i * SQUARE_WIDTH, j * SQUARE_WIDTH)
            else:
                draw_sudoku_square(i*SQUARE_WIDTH, j*SQUARE_WIDTH)

            # drawing the number
            if displayed_numbers[j][i]:
                color = "black"
                if marked_red[j][i]:
                    color = "red"
                if starting_numbers[j][i]:
                    color = "blueviolet"
                number_image = text_image_factory.render(str(displayed_numbers[j][i]), True, color)
                number_target = number_image.get_rect().move(i * SQUARE_WIDTH + .5 * SQUARE_WIDTH - .5 * number_image.get_rect().width,j * SQUARE_WIDTH + .5 * SQUARE_WIDTH - .5 * number_image.get_rect().height - 5)
                screen.blit(number_image, number_target)

    if game_over:
        draw_win_screen()




    pygame.display.flip()

    clock.tick(FRAMES_PER_SECOND)

pygame.quit()
