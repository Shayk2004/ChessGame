import pygame
import requests
import rembg
import random
from io import BytesIO

# Initialise pygame module
pygame.init()

# Setting Width and height of the Chess Game screen
WIDTH = 1000
HEIGHT = 900

screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption('Chess Game')

font = pygame.font.Font('freesansbold.ttf', 20)
medium_font = pygame.font.Font('freesansbold.ttf', 40)
big_font = pygame.font.Font('freesansbold.ttf', 50)

timer = pygame.time.Clock()
fps = 60

# --- Board Setup ---
# Appearance lists (for drawing) remain unchanged.
white_appearance = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook',
                    'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn']
black_appearance = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook',
                'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn']

# Locations for pieces
white_locations = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0),
                   (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1)]
black_locations = [(0, 7), (1, 7), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7),
                   (0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6)]

# Ability lists – these determine move behaviour.
# Start with a copy of the appearance lists.
white_ability = white_appearance.copy()
black_ability = black_appearance.copy()

# For the back rank (first 8 pieces), randomize the ability for all except the king (index 3)
for i in range(8):
    if i != 3:  # keep king unchanged
        white_ability[i] = random.choice(['rook', 'knight', 'bishop', 'queen'])
        black_ability[i] = random.choice(['rook', 'knight', 'bishop', 'queen'])

# Captured pieces (we show captured pieces based on appearance)
captured_pieces_white = []
captured_pieces_black = []

# Turn management variables:
# 0 - white's turn no selection; 1 - white's turn piece selected;
# 2 - black's turn no selection; 3 - black's turn piece selected
turn_step = 0
selection = 100
valid_moves = []

# URL for chess pieces images (sprites remain fixed by appearance)
image_urls = ['https://media.geeksforgeeks.org/wp-content/uploads/20240302025946/black_queen.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025948/black_king.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025345/black_rook.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025951/black_bishop.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025947/black_knight.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025945/black_pawn.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025952/white_queen.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025943/white_king.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025949/white_rook.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025944/white_bishop.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025325/white_knight.png',
              'https://media.geeksforgeeks.org/wp-content/uploads/20240302025953/white_pawn.png']

# load in game piece images (sprites) – these are used for drawing based on appearance.
black_queen = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[0]).content)))
black_queen = pygame.transform.scale(black_queen, (80, 80))
black_queen_small = pygame.transform.scale(black_queen, (45, 45))
black_king = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[1]).content)))
black_king = pygame.transform.scale(black_king, (80, 80))
black_king_small = pygame.transform.scale(black_king, (45, 45))
black_rook = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[2]).content)))
black_rook = pygame.transform.scale(black_rook, (80, 80))
black_rook_small = pygame.transform.scale(black_rook, (45, 45))
black_bishop = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[3]).content)))
black_bishop = pygame.transform.scale(black_bishop, (80, 80))
black_bishop_small = pygame.transform.scale(black_bishop, (45, 45))
black_knight = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[4]).content)))
black_knight = pygame.transform.scale(black_knight, (80, 80))
black_knight_small = pygame.transform.scale(black_knight, (45, 45))
black_pawn = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[5]).content)))
black_pawn = pygame.transform.scale(black_pawn, (65, 65))
black_pawn_small = pygame.transform.scale(black_pawn, (45, 45))
white_queen = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[6]).content)))
white_queen = pygame.transform.scale(white_queen, (80, 80))
white_queen_small = pygame.transform.scale(white_queen, (45, 45))
white_king = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[7]).content)))
white_king = pygame.transform.scale(white_king, (80, 80))
white_king_small = pygame.transform.scale(white_king, (45, 45))
white_rook = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[8]).content)))
white_rook = pygame.transform.scale(white_rook, (80, 80))
white_rook_small = pygame.transform.scale(white_rook, (45, 45))
white_bishop = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[9]).content)))
white_bishop = pygame.transform.scale(white_bishop, (80, 80))
white_bishop_small = pygame.transform.scale(white_bishop, (45, 45))
white_knight = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[10]).content)))
white_knight = pygame.transform.scale(white_knight, (80, 80))
white_knight_small = pygame.transform.scale(white_knight, (45, 45))
white_pawn = pygame.image.load(BytesIO(rembg.remove(requests.get(image_urls[11]).content)))
white_pawn = pygame.transform.scale(white_pawn, (65, 65))
white_pawn_small = pygame.transform.scale(white_pawn, (45, 45))

# Lists for drawing images – order here must match what you expect from piece_list lookup.
white_images = [white_pawn, white_queen, white_king, white_knight, white_rook, white_bishop]
small_white_images = [white_pawn_small, white_queen_small, white_king_small, white_knight_small, white_rook_small, white_bishop_small]
black_images = [black_pawn, black_queen, black_king, black_knight, black_rook, black_bishop]
small_black_images = [black_pawn_small, black_queen_small, black_king_small, black_knight_small, black_rook_small, black_bishop_small]

# The reference list used to find the correct sprite image.
piece_list = ['pawn', 'queen', 'king', 'knight', 'rook', 'bishop']

# check variables / flashing counter
counter = 0
winner = ''
game_over = False

# --- Drawing Functions ---

def draw_board():
    for i in range(32):
        column = i % 4
        row = i // 4
        if row % 2 == 0:
            pygame.draw.rect(screen, 'light gray', [600 - (column * 200), row * 100, 100, 100])
        else:
            pygame.draw.rect(screen, 'light gray', [700 - (column * 200), row * 100, 100, 100])
        pygame.draw.rect(screen, 'gray', [0, 800, WIDTH, 100])
        pygame.draw.rect(screen, 'gold', [0, 800, WIDTH, 100], 5)
        pygame.draw.rect(screen, 'gold', [800, 0, 200, HEIGHT], 5)
        status_text = ['White: Select a Piece to Move!', 'White: Select a Destination!',
                       'Black: Select a Piece to Move!', 'Black: Select a Destination!']
    screen.blit(big_font.render(status_text[turn_step], True, 'black'), (20, 820))
    for i in range(9):
        pygame.draw.line(screen, 'black', (0, 100 * i), (800, 100 * i), 2)
        pygame.draw.line(screen, 'black', (100 * i, 0), (100 * i, 800), 2)
    screen.blit(medium_font.render('FORFEIT', True, 'black'), (810, 830))

def draw_pieces():
    # Draw white pieces using white_appearance for sprite selection
    for i in range(len(white_appearance)):
        index = piece_list.index(white_appearance[i])
        if white_appearance[i] == 'pawn':
            screen.blit(white_pawn, (white_locations[i][0] * 100 + 22, white_locations[i][1] * 100 + 30))
        else:
            screen.blit(white_images[index], (white_locations[i][0] * 100 + 10, white_locations[i][1] * 100 + 10))
        if turn_step < 2 and selection == i:
            pygame.draw.rect(screen, 'red', [white_locations[i][0] * 100 + 1, white_locations[i][1] * 100 + 1, 100, 100], 2)
    # Draw black pieces using black_appearance for sprite selection
    for i in range(len(black_appearance)):
        index = piece_list.index(black_appearance[i])
        if black_appearance[i] == 'pawn':
            screen.blit(black_pawn, (black_locations[i][0] * 100 + 22, black_locations[i][1] * 100 + 30))
        else:
            screen.blit(black_images[index], (black_locations[i][0] * 100 + 10, black_locations[i][1] * 100 + 10))
        if turn_step >= 2 and selection == i:
            pygame.draw.rect(screen, 'blue', [black_locations[i][0] * 100 + 1, black_locations[i][1] * 100 + 1, 100, 100], 2)

def draw_valid(moves):
    color = 'red' if turn_step < 2 else 'blue'
    for move in moves:
        pygame.draw.circle(screen, color, (move[0] * 100 + 50, move[1] * 100 + 50), 5)

def draw_captured():
    for i in range(len(captured_pieces_white)):
        captured_piece = captured_pieces_white[i]
        index = piece_list.index(captured_piece)
        screen.blit(small_black_images[index], (825, 5 + 50 * i))
    for i in range(len(captured_pieces_black)):
        captured_piece = captured_pieces_black[i]
        index = piece_list.index(captured_piece)
        screen.blit(small_white_images[index], (925, 5 + 50 * i))

def draw_check():
    if turn_step < 2:
        if 'king' in white_appearance:
            king_index = white_appearance.index('king')
            king_location = white_locations[king_index]
            for opts in white_options:
                if king_location in opts and counter < 15:
                    pygame.draw.rect(screen, 'dark red', [white_locations[king_index][0] * 100 + 1,
                                                           white_locations[king_index][1] * 100 + 1, 100, 100], 5)
    else:
        if 'king' in black_appearance:
            king_index = black_appearance.index('king')
            king_location = black_locations[king_index]
            for opts in black_options:
                if king_location in opts and counter < 15:
                    pygame.draw.rect(screen, 'dark blue', [black_locations[king_index][0] * 100 + 1,
                                                            black_locations[king_index][1] * 100 + 1, 100, 100], 5)

def draw_game_over():
    pygame.draw.rect(screen, 'black', [200, 200, 400, 70])
    screen.blit(font.render(f'{winner} won the game!', True, 'white'), (210, 210))
    screen.blit(font.render('Press ENTER to Restart!', True, 'white'), (210, 240))

# --- Move Generation Functions ---
# Each function accepts optional friends_list/enemies_list parameters.
def check_pawn(position, color, friends_list=None, enemies_list=None):
    moves_list = []
    if friends_list is None or enemies_list is None:
        if color == 'white':
            friends_list = white_locations
            enemies_list = black_locations
        else:
            friends_list = black_locations
            enemies_list = white_locations
    if color == 'white':
        if (position[0], position[1] + 1) not in friends_list and (position[0], position[1] + 1) not in enemies_list and position[1] < 7:
            moves_list.append((position[0], position[1] + 1))
        if (position[0], position[1] + 2) not in friends_list and (position[0], position[1] + 2) not in enemies_list and position[1] == 1:
            moves_list.append((position[0], position[1] + 2))
        if (position[0] + 1, position[1] + 1) in enemies_list:
            moves_list.append((position[0] + 1, position[1] + 1))
        if (position[0] - 1, position[1] + 1) in enemies_list:
            moves_list.append((position[0] - 1, position[1] + 1))
    else:
        if (position[0], position[1] - 1) not in friends_list and (position[0], position[1] - 1) not in enemies_list and position[1] > 0:
            moves_list.append((position[0], position[1] - 1))
        if (position[0], position[1] - 2) not in friends_list and (position[0], position[1] - 2) not in enemies_list and position[1] == 6:
            moves_list.append((position[0], position[1] - 2))
        if (position[0] + 1, position[1] - 1) in enemies_list:
            moves_list.append((position[0] + 1, position[1] - 1))
        if (position[0] - 1, position[1] - 1) in enemies_list:
            moves_list.append((position[0] - 1, position[1] - 1))
    return moves_list

def check_rook(position, color, friends_list=None, enemies_list=None):
    moves_list = []
    if friends_list is None or enemies_list is None:
        if color == 'white':
            friends_list = white_locations
            enemies_list = black_locations
        else:
            friends_list = black_locations
            enemies_list = white_locations
    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        chain = 1
        while True:
            new_pos = (position[0] + chain * dx, position[1] + chain * dy)
            if 0 <= new_pos[0] <= 7 and 0 <= new_pos[1] <= 7 and new_pos not in friends_list:
                moves_list.append(new_pos)
                if new_pos in enemies_list:
                    break
                chain += 1
            else:
                break
    return moves_list

def check_knight(position, color, friends_list=None, enemies_list=None):
    moves_list = []
    if friends_list is None or enemies_list is None:
        if color == 'white':
            friends_list = white_locations
            enemies_list = black_locations
        else:
            friends_list = black_locations
            enemies_list = white_locations
    targets = [(1, 2), (1, -2), (2, 1), (2, -1),
               (-1, 2), (-1, -2), (-2, 1), (-2, -1)]
    for dx, dy in targets:
        new_pos = (position[0] + dx, position[1] + dy)
        if 0 <= new_pos[0] <= 7 and 0 <= new_pos[1] <= 7 and new_pos not in friends_list:
            moves_list.append(new_pos)
    return moves_list

def check_bishop(position, color, friends_list=None, enemies_list=None):
    moves_list = []
    if friends_list is None or enemies_list is None:
        if color == 'white':
            friends_list = white_locations
            enemies_list = black_locations
        else:
            friends_list = black_locations
            enemies_list = white_locations
    for dx, dy in [(1, -1), (-1, -1), (1, 1), (-1, 1)]:
        chain = 1
        while True:
            new_pos = (position[0] + chain * dx, position[1] + chain * dy)
            if 0 <= new_pos[0] <= 7 and 0 <= new_pos[1] <= 7 and new_pos not in friends_list:
                moves_list.append(new_pos)
                if new_pos in enemies_list:
                    break
                chain += 1
            else:
                break
    return moves_list

def check_queen(position, color, friends_list=None, enemies_list=None):
    if friends_list is None or enemies_list is None:
        if color == 'white':
            friends_list = white_locations
            enemies_list = black_locations
        else:
            friends_list = black_locations
            enemies_list = white_locations
    moves_list = check_bishop(position, color, friends_list, enemies_list)
    moves_list += check_rook(position, color, friends_list, enemies_list)
    return moves_list

def check_king(position, color):
    # Modified check_king function that also handles capture simulation
    if color == 'white':
        friends_list = white_locations
        enemies_list = black_locations
        enemy_pieces = black_ability  # use ability list for move generation
        enemy_color = 'black'
    else:
        friends_list = black_locations
        enemies_list = white_locations
        enemy_pieces = white_ability
        enemy_color = 'white'

    king_offsets = [(-1, -1), (-1, 0), (-1, 1),
               (0, -1),           (0, 1),
               (1, -1),  (1, 0),  (1, 1)]
    potential_moves = []
    for dx, dy in king_offsets:
        nx, ny = position[0] + dx, position[1] + dy
        if 0 <= nx <= 7 and 0 <= ny <= 7 and (nx, ny) not in friends_list:
            potential_moves.append((nx, ny))
    enemy_attacks = set()
    for i, e_piece in enumerate(enemy_pieces):
        e_pos = enemies_list[i]
        piece_attacks = []
        if e_piece == 'pawn':
            piece_attacks = check_pawn(e_pos, enemy_color)
        elif e_piece == 'rook':
            piece_attacks = check_rook(e_pos, enemy_color)
        elif e_piece == 'knight':
            piece_attacks = check_knight(e_pos, enemy_color)
        elif e_piece == 'bishop':
            piece_attacks = check_bishop(e_pos, enemy_color)
        elif e_piece == 'queen':
            piece_attacks = check_queen(e_pos, enemy_color)
        elif e_piece == 'king':
            for ddx, ddy in king_offsets:
                ex, ey = e_pos[0] + ddx, e_pos[1] + ddy
                if 0 <= ex <= 7 and 0 <= ey <= 7:
                    piece_attacks.append((ex, ey))
        enemy_attacks.update(piece_attacks)
    safe_moves = []
    for move in potential_moves:
        if move in enemies_list:
            temp_enemies_list = list(enemies_list)
            temp_enemy_pieces = list(enemy_pieces)
            idx = temp_enemies_list.index(move)
            temp_enemies_list.pop(idx)
            temp_enemy_pieces.pop(idx)
            temp_attacks = set()
            for j, e_piece2 in enumerate(temp_enemy_pieces):
                e_pos2 = temp_enemies_list[j]
                sub_attacks = []
                if e_piece2 == 'pawn':
                    sub_attacks = check_pawn(e_pos2, enemy_color, friends_list=temp_enemies_list,
                                              enemies_list=(white_locations if enemy_color=='black' else black_locations))
                elif e_piece2 == 'rook':
                    sub_attacks = check_rook(e_pos2, enemy_color, friends_list=temp_enemies_list,
                                              enemies_list=(white_locations if enemy_color=='black' else black_locations))
                elif e_piece2 == 'knight':
                    sub_attacks = check_knight(e_pos2, enemy_color, friends_list=temp_enemies_list,
                                                enemies_list=(white_locations if enemy_color=='black' else black_locations))
                elif e_piece2 == 'bishop':
                    sub_attacks = check_bishop(e_pos2, enemy_color, friends_list=temp_enemies_list,
                                                enemies_list=(white_locations if enemy_color=='black' else black_locations))
                elif e_piece2 == 'queen':
                    sub_attacks = check_queen(e_pos2, enemy_color, friends_list=temp_enemies_list,
                                               enemies_list=(white_locations if enemy_color=='black' else black_locations))
                elif e_piece2 == 'king':
                    for ddx, ddy in king_offsets:
                        ex, ey = e_pos2[0] + ddx, e_pos2[1] + ddy
                        if 0 <= ex <= 7 and 0 <= ey <= 7:
                            sub_attacks.append((ex, ey))
                temp_attacks.update(sub_attacks)
            if move not in temp_attacks:
                safe_moves.append(move)
        else:
            if move not in enemy_attacks:
                safe_moves.append(move)
    return safe_moves

def is_king_in_check(color, my_pieces, my_locations, opp_pieces, opp_locations):
    if 'king' not in my_pieces:
        return False
    king_index = my_pieces.index('king')
    king_pos = my_locations[king_index]
    attacked_squares = set()
    opponent_color = 'black' if color == 'white' else 'white'
    for i, piece in enumerate(opp_pieces):
        pos = opp_locations[i]
        if piece == 'pawn':
            squares = check_pawn(pos, opponent_color, friends_list=opp_locations, enemies_list=my_locations)
        elif piece == 'rook':
            squares = check_rook(pos, opponent_color, friends_list=opp_locations, enemies_list=my_locations)
        elif piece == 'knight':
            squares = check_knight(pos, opponent_color, friends_list=opp_locations, enemies_list=my_locations)
        elif piece == 'bishop':
            squares = check_bishop(pos, opponent_color, friends_list=opp_locations, enemies_list=my_locations)
        elif piece == 'queen':
            squares = check_queen(pos, opponent_color, friends_list=opp_locations, enemies_list=my_locations)
        elif piece == 'king':
            king_offsets = [(-1, -1), (-1, 0), (-1, 1),
                            (0, -1),         (0, 1),
                            (1, -1), (1, 0), (1, 1)]
            squares = []
            for dx, dy in king_offsets:
                x2, y2 = pos[0] + dx, pos[1] + dy
                if 0 <= x2 <= 7 and 0 <= y2 <= 7:
                    squares.append((x2, y2))
        attacked_squares.update(squares)
    return (king_pos in attacked_squares)

def check_options(pieces, locations, turn):
    # 'pieces' here is the ability list (either white_ability or black_ability)
    if turn == 'white':
        my_pieces = white_ability
        my_locations = white_locations
        opp_pieces = black_ability
        opp_locations = black_locations
    else:
        my_pieces = black_ability
        my_locations = black_locations
        opp_pieces = white_ability
        opp_locations = white_locations

    all_legal_moves = []
    for i in range(len(pieces)):
        piece = pieces[i]
        pos = locations[i]
        if piece == 'pawn':
            candidate_moves = check_pawn(pos, turn)
        elif piece == 'rook':
            candidate_moves = check_rook(pos, turn)
        elif piece == 'knight':
            candidate_moves = check_knight(pos, turn)
        elif piece == 'bishop':
            candidate_moves = check_bishop(pos, turn)
        elif piece == 'queen':
            candidate_moves = check_queen(pos, turn)
        elif piece == 'king':
            candidate_moves = check_king(pos, turn)
        piece_legal_moves = []
        for move in candidate_moves:
            temp_my_pieces = list(my_pieces)
            temp_my_locations = list(my_locations)
            temp_opp_pieces = list(opp_pieces)
            temp_opp_locations = list(opp_locations)
            temp_my_locations[i] = move
            if move in temp_opp_locations:
                cap_i = temp_opp_locations.index(move)
                temp_opp_locations.pop(cap_i)
                temp_opp_pieces.pop(cap_i)
            if not is_king_in_check(turn, temp_my_pieces, temp_my_locations, temp_opp_pieces, temp_opp_locations):
                piece_legal_moves.append(move)
        all_legal_moves.append(piece_legal_moves)
    return all_legal_moves

def check_valid_moves():
    if turn_step < 2:
        options_list = white_options
    else:
        options_list = black_options
    return options_list[selection] if selection != 100 else []

# --- Main Game Loop ---
black_options = check_options(black_ability, black_locations, 'black')
white_options = check_options(white_ability, white_locations, 'white')
run = True
while run:
    timer.tick(fps)
    if counter < 30:
        counter += 1
    else:
        counter = 0
    screen.fill('dark gray')
    draw_board()
    draw_pieces()
    draw_captured()
    draw_check()
    if selection != 100:
        valid_moves = check_valid_moves()
        draw_valid(valid_moves)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_over:
            x_coord = event.pos[0] // 100
            y_coord = event.pos[1] // 100
            click_coords = (x_coord, y_coord)
            if turn_step <= 1:
                if click_coords in [(8, 8), (9, 8)]:
                    winner = 'black'
                if click_coords in white_locations:
                    selection = white_locations.index(click_coords)
                    if turn_step == 0:
                        turn_step = 1
                if click_coords in valid_moves and selection != 100:
                    white_locations[selection] = click_coords
                    # Promotion check for white pawn reaching last row (row 7)
                    if white_appearance[selection] == 'pawn' and white_locations[selection][1] == 7:
                        white_appearance[selection] = 'queen'
                        white_ability[selection] = random.choice(['rook', 'knight', 'bishop', 'queen'])
                    if click_coords in black_locations:
                        black_index = black_locations.index(click_coords)
                        captured_pieces_white.append(black_appearance[black_index])
                        if black_ability[black_index] == 'king':
                            winner = 'white'
                        black_locations.pop(black_index)
                        black_ability.pop(black_index)
                        black_appearance.pop(black_index)
                    black_options = check_options(black_ability, black_locations, 'black')
                    white_options = check_options(white_ability, white_locations, 'white')
                    turn_step = 2
                    selection = 100
                    valid_moves = []
            if turn_step > 1:
                if click_coords in [(8, 8), (9, 8)]:
                    winner = 'white'
                if click_coords in black_locations:
                    selection = black_locations.index(click_coords)
                    if turn_step == 2:
                        turn_step = 3
                if click_coords in valid_moves and selection != 100:
                    black_locations[selection] = click_coords
                    # Promotion check for black pawn reaching last row (row 0)
                    if black_appearance[selection] == 'pawn' and black_locations[selection][1] == 0:
                        black_appearance[selection] = 'queen'
                        black_ability[selection] = random.choice(['rook', 'knight', 'bishop', 'queen'])
                    if click_coords in white_locations:
                        white_index = white_locations.index(click_coords)
                        captured_pieces_black.append(white_appearance[white_index])
                        if white_ability[white_index] == 'king':
                            winner = 'black'
                        white_locations.pop(white_index)
                        white_ability.pop(white_index)
                        white_appearance.pop(white_index)
                    black_options = check_options(black_ability, black_locations, 'black')
                    white_options = check_options(white_ability, white_locations, 'white')
                    turn_step = 0
                    selection = 100
                    valid_moves = []
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_RETURN:
                game_over = False
                winner = ''
                # Reinitialize white appearance and ability
                white_appearance = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook',
                                'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn']
                white_ability = white_appearance.copy()
                for i in range(8):
                    if i != 3:
                        white_ability[i] = random.choice(['rook', 'knight', 'bishop', 'queen'])
                white_locations = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0),
                                   (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1)]
                # Reinitialize black appearance and ability
                black_appearance = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook',
                                'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn']
                black_ability = black_appearance.copy()
                for i in range(8):
                    if i != 3:
                        black_ability[i] = random.choice(['rook', 'knight', 'bishop', 'queen'])
                black_locations = [(0, 7), (1, 7), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7),
                                   (0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6)]
                captured_pieces_white = []
                captured_pieces_black = []
                turn_step = 0
                selection = 100
                valid_moves = []
                black_options = check_options(black_ability, black_locations, 'black')
                white_options = check_options(white_ability, white_locations, 'white')

    if winner != '':
        game_over = True
        draw_game_over()

    pygame.display.flip()

pygame.quit()
