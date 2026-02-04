import pygame
import math
import sys

# Инициализация Pygame
pygame.init()

# Получение информации о текущем экране
info = pygame.display.Info()
clock = pygame.time.Clock()
FULLSCREEN_SIZE = (info.current_w, info.current_h)
is_fullscreen = False

# Устанавливаем разрешение экрана
screen_width, screen_height = 1280, 720

# Устанавливаем окно игры
screen = pygame.display.set_mode((screen_width, screen_height))
current_size = screen.get_size()

# Создаем виртуальную поверхность для рисования
virtual_surface = pygame.Surface((screen_width, screen_height))

pygame.display.set_caption("chill guy")

def load_image(path):
    return pygame.image.load(path).convert_alpha()

def load_sound(path):
    return pygame.mixer.Sound(path)


def load_resources():
    global icon_magazine, coin_sprite, coin_sprite_scaled, equals_sprite, equals_sprite_scaled
    global baxkground, baxkground_scaled, background_music, clicked_sound_effect, error_click_sound_effect
    global chill_guy_sprite, avto_clicer_sprite, avto_clicer_sprite_scaled, avto_clicer_2_sprite, avto_clicer_2_sprite_scaled
    global avto_clicer_3_sprite, avto_clicer_3_sprite_scaled, avto_clicer_4_sprite, avto_clicer_4_sprite_scaled
    global iron_click_sprite, iron_click_sprite_scaled, silver_click_sprite, silver_click_sprite_scaled
    global gold_click_sprite, gold_click_sprite_scaled, diamond_click_sprite, diamond_click_sprite_scaled
    global platinum_click_sprite, platinum_click_sprite_scaled, uranium_click_sprite, uranium_click_sprite_scaled

    icon_magazine = load_image("assets/icon_shop.png")
    coin_sprite = load_image("assets/coin.png")
    coin_sprite_scaled = pygame.transform.scale(coin_sprite, (100, 100))
    equals_sprite = load_image("assets/equals.png")
    equals_sprite_scaled = pygame.transform.scale(equals_sprite, (100, 100))
    baxkground = load_image("assets/background.jpg")
    baxkground_scaled = pygame.transform.scale(baxkground, (screen_width, screen_height))

    background_music = load_sound("assets/chill-guy-piano-269950.mp3")
    clicked_sound_effect = load_sound("assets/mixkit-classic-click-1117.wav")
    error_click_sound_effect = load_sound("assets/mixkit-click-error-1110.wav")

    chill_guy_sprite = load_image("assets/chill_guy.png")

    avto_clicer_sprite = load_image("assets/AvtoClicker_1.jpg")
    avto_clicer_sprite_scaled = pygame.transform.scale(avto_clicer_sprite, (400, 150))

    avto_clicer_2_sprite = load_image("assets/AvtoClicker_5k.jpg")
    avto_clicer_2_sprite_scaled = pygame.transform.scale(avto_clicer_2_sprite, (400, 150))

    avto_clicer_3_sprite = load_image("assets/AvtoClicker_150k.jpg")
    avto_clicer_3_sprite_scaled = pygame.transform.scale(avto_clicer_3_sprite, (400, 150))

    avto_clicer_4_sprite = load_image("assets/AvtoClicker_1m.jpg")
    avto_clicer_4_sprite_scaled = pygame.transform.scale(avto_clicer_4_sprite, (400, 150))

    iron_click_sprite = load_image("assets/PowerClick_5.jpg")
    iron_click_sprite_scaled = pygame.transform.scale(iron_click_sprite, (400, 150))

    silver_click_sprite = load_image("assets/PowerClick_25.jpg")
    silver_click_sprite_scaled = pygame.transform.scale(silver_click_sprite, (400, 150))

    gold_click_sprite = load_image("assets/PowerClick_3k.jpg")
    gold_click_sprite_scaled = pygame.transform.scale(gold_click_sprite, (400, 150))

    diamond_click_sprite = load_image("assets/PowerClick_1m.jpg")
    diamond_click_sprite_scaled = pygame.transform.scale(diamond_click_sprite, (400, 150))

    platinum_click_sprite = load_image("assets/PowerClick_25m.jpg")
    platinum_click_sprite_scaled = pygame.transform.scale(platinum_click_sprite, (400, 150))

    uranium_click_sprite = load_image("assets/PowerClick_100m.jpg")
    uranium_click_sprite_scaled = pygame.transform.scale(uranium_click_sprite, (400, 150))

# Цвета
white = (255, 255, 255)
green = (0, 255, 0)
red = (255, 0, 0)
black = (0, 0, 0)
orange = (255, 165, 0)

# Фон и кнопки меню
main_menu_fon = pygame.Surface((screen_width, screen_height))
main_menu_fon.fill(black)

main_menu_button_x = 320
main_menu_button_y = 120
main_menu_button = pygame.Surface((main_menu_button_x, main_menu_button_y))
main_menu_button.fill(white)
main_menu_button_pos = (620 - main_menu_button_x / 2, 250)
main_menu_button_rect = pygame.Rect(main_menu_button_pos, (main_menu_button_x, main_menu_button_y))

main_menu_button_setting_x = 320
main_menu_button_setting_y = 120
main_menu_button_setting = pygame.Surface((main_menu_button_setting_x, main_menu_button_setting_y))
main_menu_button_setting.fill(red)
main_menu_button_setting_pos = (620 - main_menu_button_setting_x / 2, 400)
main_menu_button_setting_rect = pygame.Rect(main_menu_button_setting_pos, (main_menu_button_setting_x, main_menu_button_setting_y))

# Состояния игры
main_game = True  # Set main_game to True directly

# Игровые элементы
chill_guy_x = 477
chill_guy_y = 523
chill_guy = pygame.Surface((chill_guy_x, chill_guy_y))
chill_guy.fill(white)
chill_guy_pos = (650, 100)
chill_guy_rect = pygame.Rect(chill_guy_pos, (chill_guy_x, chill_guy_y))

magazin_pos = (10, 10)

avto_clicer_x = 400
avto_clicer_y = 150
avto_clicer = pygame.Surface((avto_clicer_x, avto_clicer_y))
avto_clicer.fill(white)
avto_clicer_pos = (10, 170)
avto_clicer_rect = pygame.Rect(avto_clicer_pos, (avto_clicer_x, avto_clicer_y))

avto_clicer_2_x = 400
avto_clicer_2_y = 150
avto_clicer_2 = pygame.Surface((avto_clicer_2_x, avto_clicer_2_y))
avto_clicer_2.fill(white)
avto_clicer_2_pos = (10, 510)
avto_clicer_2_rect = pygame.Rect(avto_clicer_2_pos, (avto_clicer_2_x, avto_clicer_2_y))

# Additional auto-clickers
avto_clicer_3_x = 400
avto_clicer_3_y = 150
avto_clicer_3 = pygame.Surface((avto_clicer_3_x, avto_clicer_3_y))
avto_clicer_3.fill(white)
avto_clicer_3_pos = (10, 850)
avto_clicer_3_rect = pygame.Rect(avto_clicer_3_pos, (avto_clicer_3_x, avto_clicer_3_y))

avto_clicer_4_x = 400
avto_clicer_4_y = 150
avto_clicer_4 = pygame.Surface((avto_clicer_4_x, avto_clicer_4_y))
avto_clicer_4.fill(white)
avto_clicer_4_pos = (10, 1190)
avto_clicer_4_rect = pygame.Rect(avto_clicer_4_pos, (avto_clicer_4_x, avto_clicer_4_y))

iron_click_func = 5
iron_click_x = 400
iron_click_y = 150
iron_click = pygame.Surface((iron_click_x, iron_click_y))
iron_click.fill(white)
iron_click_pos = (10, 340)
iron_click_rect = pygame.Rect(iron_click_pos, (iron_click_x, iron_click_y))

silver_click_func = 25
silver_click_x = 400
silver_click_y = 150
silver_click = pygame.Surface((silver_click_x, silver_click_y))
silver_click.fill(white)
silver_click_pos = (10, 680)
silver_click_rect = pygame.Rect(silver_click_pos, (silver_click_x, silver_click_y))

# Additional clicker type
gold_click_func = 3000
gold_click_x = 400
gold_click_y = 150
gold_click = pygame.Surface((gold_click_x, gold_click_y))
gold_click.fill(white)
gold_click_pos = (10, 1020)
gold_click_rect = pygame.Rect(gold_click_pos, (gold_click_x, gold_click_y))

# Additional clicker type
diamond_click_func = 1000000
diamond_click_x = 400
diamond_click_y = 150
diamond_click = pygame.Surface((diamond_click_x, diamond_click_y))
diamond_click.fill(white)
diamond_click_pos = (10, 1360)
diamond_click_rect = pygame.Rect(diamond_click_pos, (diamond_click_x, diamond_click_y))

# Additional clicker type
platinum_click_func = 10000000
platinum_click_x = 400
platinum_click_y = 150
platinum_click = pygame.Surface((platinum_click_x, platinum_click_y))
platinum_click.fill(white)
platinum_click_pos = (10, 1700)
platinum_click_rect = pygame.Rect(platinum_click_pos, (platinum_click_x, platinum_click_y))

# Additional clicker type
uranium_click_func = 100000000
uranium_click_x = 400
uranium_click_y = 150
uranium_click = pygame.Surface((uranium_click_x, uranium_click_y))
uranium_click.fill(white)
uranium_click_pos = (10, 2040)
uranium_click_rect = pygame.Rect(uranium_click_pos, (uranium_click_x, uranium_click_y))

scrool_x = 450
scrool_y = screen_height
scrool = pygame.Surface((scrool_x, scrool_y), pygame.SRCALPHA)  # Enable transparency
scrool.fill((0, 0, 0))  # Fill with transparent color
scrool.set_alpha(128)  # Устанавливаем прозрачность на 50%
scrool_pos = (0, 0)
scrool_rect = pygame.Rect(scrool_pos, (scrool_x, scrool_y))

scrool_rectangle_x = 20
scrool_rectangle_y = 50
scrool_rectangle = pygame.Surface((scrool_rectangle_x, scrool_rectangle_y))
scrool_rectangle.fill(green)
scrool_rectangle_pos = (420, 10)
scrool_rectangle_rect = pygame.Rect(scrool_rectangle_pos, (scrool_rectangle_x, scrool_rectangle_y))

scroll_content = pygame.Surface((scrool_x, 3000), pygame.SRCALPHA)  # Increase height of scrollable content

# Счетчик
counter = 0
# Флаг, чтобы отслеживать, было ли нажатие
clicked = False

plus = 0
draw_plus = False
plus_timer_start = 0  # Время начала отсчета для таймера
alpha = 255  # Начальная прозрачность текста (255 — полностью непрозрачный)

auto_clicker_enabled = False
auto_clicker_start_time = 0
auto_clicker_enabled_2 = False
auto_clicker_start_time_2 = 0

auto_clicker_start_times = []
auto_clicker_2_start_times = []
auto_clicker_3_start_times = []  # Ensure this list is declared
auto_clicker_4_start_times = []  # Ensure this list is declared

counter_plus = 1

dragging_scroll = False  # Флаг, указывающий, что происходит перетаскивание ползунка

# Параметры для анимации уменьшения и увеличения chill_guy
chill_guy_scale = 1.0
chill_guy_target_scale = 1.0
chill_guy_scale_speed = 0.05

# Параметры для анимации покачивания chill_guy
wobble_amplitude = 10  # Амплитуда покачивания
wobble_frequency = 7.5  # Частота покачивания
wobble_phase = 0  # Начальная фаза покачивания

# Constants
WORLD_RECORD_CPS = 14.1  # World record for clicks per second
DISABLE_CLICK_DURATION = 15000  # Duration to disable clicks in milliseconds

# Variables
click_times = []
click_disabled_until = 0

drag_factor = 0.38  # New variable to increase scroll effect

def check_click_speed():
    global click_times, click_disabled_until
    current_time = pygame.time.get_ticks()
    click_times = [t for t in click_times if current_time - t <= 1000]  # Keep only clicks within the last second
    cps = len(click_times)
    if cps > WORLD_RECORD_CPS:
        click_disabled_until = current_time + DISABLE_CLICK_DURATION

def update_rects():
    global main_menu_button_rect, main_menu_button_setting_rect, chill_guy_rect, iron_click_rect, avto_clicer_rect, avto_clicer_2_rect, silver_click_rect, avto_clicer_3_rect, avto_clicer_4_rect, gold_click_rect, diamond_click_rect, platinum_click_rect, uranium_click_rect
    main_menu_button_rect = main_menu_button.get_rect(topleft=main_menu_button_pos)
    main_menu_button_setting_rect = main_menu_button_setting.get_rect(topleft=main_menu_button_setting_pos)
    chill_guy_rect = chill_guy.get_rect(topleft=chill_guy_pos)
    iron_click_rect = iron_click.get_rect(topleft=(iron_click_pos))
    avto_clicer_rect = avto_clicer.get_rect(topleft=(avto_clicer_pos))
    avto_clicer_2_rect = avto_clicer_2.get_rect(topleft=(avto_clicer_2_pos))
    silver_click_rect = silver_click.get_rect(topleft=(silver_click_pos))
    avto_clicer_3_rect = avto_clicer_3.get_rect(topleft=(avto_clicer_3_pos))
    avto_clicer_4_rect = avto_clicer_4.get_rect(topleft=(avto_clicer_4_pos))
    gold_click_rect = gold_click.get_rect(topleft=(gold_click_pos))
    diamond_click_rect = diamond_click.get_rect(topleft=(diamond_click_pos))
    platinum_click_rect = platinum_click.get_rect(topleft=(platinum_click_pos))
    uranium_click_rect = uranium_click.get_rect(topleft=(uranium_click_pos))

# Инициализация Rect при запуске
update_rects()

# Шрифт для отображения счета
font = pygame.font.Font("assets/PF Reminder Pro Bold.otf", 100)

def format_counter(value):
    if value >= 1_000_000_000_000_000_000:
        return f"{value // 1_000_000_000_000_000_000}S"  # Секстиллион
    elif value >= 1_000_000_000_000_000:
        return f"{value // 1_000_000_000_000_000}Qi"  # Квинтиллион
    elif value >= 1_000_000_000_000:
        return f"{value // 1_000_000_000_000}Q"  # Квадриллион
    elif value >= 1_000_000_000:
        return f"{value // 1_000_000_000}B"  # Миллиард
    elif value >= 1_000_000:
        return f"{value // 1_000_000}M"  # Миллион
    elif value >= 1_000:
        return f"{value // 1_000}k"  # Тысяча
    return str(value)

def darken_surface(surface, factor=0.30):
    """Darken a surface by a given factor."""
    dark_surface = surface.copy()
    overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, int(255 * (1 - factor))))
    dark_surface.blit(overlay, (0, 0))
    return dark_surface

scroll_speed = 10  # New variable for scroll speed

def main():
    global running, clicked, draw_plus, alpha, plus, plus_timer_start, main_game, current_size, dragging_scroll, font
    global counter, counter_plus, auto_clicker_start_times, auto_clicker_2_start_times, auto_clicker_3_start_times, auto_clicker_4_start_times, scrool_rect, chill_guy_rect, avto_clicer_rect, avto_clicer_2_rect, iron_click_rect, silver_click_rect, avto_clicer_3_rect, avto_clicer_4_rect, gold_click_rect, diamond_click_rect, platinum_click_rect, uranium_click_rect
    global scrool_pos, dy, last_mouse_y, scrool_rectangle_pos, scroll_speed, drag_factor  # Add drag_factor to global variables
    global avto_clicer_pos, avto_clicer_2_pos, iron_click_pos, silver_click_pos, avto_clicer_3_pos, avto_clicer_4_pos, gold_click_pos, diamond_click_pos, platinum_click_pos, uranium_click_pos  # Add these lines to declare position variables as global
    global chill_guy_scale, chill_guy_target_scale, wobble_phase, click_disabled_until  # Add these lines to declare scale and wobble variables as global
    
    dy = 0  # Initialize dy
    min_y = 10
    max_y = screen_height - scrool_rectangle_y - 10
    auto_clicker_4_start_times = []
    auto_clicker_5_start_times = []
    auto_clicker_6_start_times = []

    # Загрузка ресурсов
    load_resources()

    # Запуск фоновой музыки
    background_music.play(-1)

    while running:
        keys = pygame.key.get_pressed()
        mouse_pos = pygame.mouse.get_pos()  # Обновляем позицию мыши каждый кадр
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.VIDEORESIZE:
                current_size = event.size
                # Обновляем Rect при изменении размера окна
                update_rects()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Левая кнопка мыши
                    last_mouse_y = event.pos[1]
                    if scrool_rectangle_rect.collidepoint(mouse_pos):
                        dragging_scroll = True
                
                # Увеличиваем счетчик, если кликнули по chill_guy
                if chill_guy_rect.collidepoint(mouse_pos) and not clicked:
                    current_time = pygame.time.get_ticks()
                    if current_time > click_disabled_until:
                        counter += counter_plus  # Увеличиваем счетчик
                        plus += counter_plus  # Увеличиваем плюс на значение counter_plus
                        clicked = True  # Устанавливаем флаг, чтобы избежать повторного увеличения
                        draw_plus = True
                        plus_timer_start = pygame.time.get_ticks()  # Начинаем отсчёт времени
                        alpha = 255  # Сбрасываем прозрачность на 255 при новом показе текста
                        chill_guy_target_scale = 0.8  # Устанавливаем целевой масштаб для уменьшения
                        clicked_sound_effect.play()  # Проигрываем звук клика
                        click_times.append(pygame.time.get_ticks())  # Log the click time
                        check_click_speed()  # Check if click speed exceeds world record

                # Adjust mouse position for scroll offset
                adjusted_mouse_pos = (mouse_pos[0], mouse_pos[1] + scrool_rectangle_pos[1])

                if avto_clicer_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 50:
                        auto_clicker_start_times.append(pygame.time.get_ticks())
                        counter -= 50
                    else:
                        error_click_sound_effect.play()

                if avto_clicer_2_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 50000:
                        auto_clicker_2_start_times.append(pygame.time.get_ticks())
                        counter -= 50000
                    else:
                        error_click_sound_effect.play()

                if iron_click_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 100:
                        counter -= 100
                        counter_plus += iron_click_func
                    else:
                        error_click_sound_effect.play()

                if silver_click_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 3000:
                        counter -= 3000
                        counter_plus += silver_click_func
                    else:
                        error_click_sound_effect.play()

                if avto_clicer_3_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 2000000:
                        auto_clicker_3_start_times.append(pygame.time.get_ticks())
                        counter -= 2000000
                    else:
                        error_click_sound_effect.play()

                if avto_clicer_4_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 50000000:
                        auto_clicker_4_start_times.append(pygame.time.get_ticks())
                        counter -= 50000000
                    else:
                        error_click_sound_effect.play()

                if gold_click_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 200000:
                        counter -= 200000
                        counter_plus += gold_click_func
                    else:
                        error_click_sound_effect.play()

                if diamond_click_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 50000000:
                        counter -= 50000000
                        counter_plus += diamond_click_func
                    else:
                        error_click_sound_effect.play()

                if platinum_click_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 1000000000000:
                        counter -= 1000000000000
                        counter_plus += platinum_click_func
                    else:
                        error_click_sound_effect.play()

                if uranium_click_rect.collidepoint(adjusted_mouse_pos):
                    if counter >= 10000000000000:
                        counter -= 10000000000000
                        counter_plus += uranium_click_func
                    else:
                        error_click_sound_effect.play()

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:  # Левая кнопка мыши
                    dragging_scroll = False
                # Сбрасываем флаг, чтобы можно было кликать снова
                clicked = False
                chill_guy_target_scale = 1.0  # Устанавливаем целевой масштаб для увеличения

            elif event.type == pygame.MOUSEMOTION:
                if dragging_scroll:
                    dy = event.pos[1] - last_mouse_y
                    last_mouse_y = event.pos[1]
                    scrool_rectangle_pos = (scrool_rectangle_pos[0], max(min_y, min(scrool_rectangle_pos[1] + dy, max_y)))
                    scrool_rectangle_rect.topleft = scrool_rectangle_pos  # Update the rect position

            elif event.type == pygame.MOUSEWHEEL and scrool_rect.collidepoint(mouse_pos):
                dy = -event.y * scroll_speed  # Use scroll_speed for scrolling
                scrool_rectangle_pos = (scrool_rectangle_pos[0], max(min_y, min(scrool_rectangle_pos[1] + dy, max_y)))
                scrool_rectangle_rect.topleft = scrool_rectangle_pos  # Update the rect position

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        # Логика игры
        if main_game:
            virtual_surface.fill(black)  # Очистка виртуальной поверхности перед рисованием игры        
            virtual_surface.blit(baxkground_scaled, (0, 0))

            virtual_surface.blit(coin_sprite_scaled, (785, 50))
            #virtual_surface.blit(equals_sprite_scaled, (850, 50))

            virtual_surface.blit(scrool, scrool_pos)

            # Darken buttons if the player doesn't have enough money
            avto_clicer_display = avto_clicer_sprite_scaled if counter >= 50 else darken_surface(avto_clicer_sprite_scaled)
            avto_clicer_2_display = avto_clicer_2_sprite_scaled if counter >= 50000 else darken_surface(avto_clicer_2_sprite_scaled)
            avto_clicer_3_display = avto_clicer_3_sprite_scaled if counter >= 2000000 else darken_surface(avto_clicer_3_sprite_scaled)
            avto_clicer_4_display = avto_clicer_4_sprite_scaled if counter >= 50000000 else darken_surface(avto_clicer_4_sprite_scaled)

            iron_click_display = iron_click_sprite_scaled if counter >= 100 else darken_surface(iron_click_sprite_scaled)
            silver_click_display = silver_click_sprite_scaled if counter >= 3000 else darken_surface(silver_click_sprite_scaled)
            gold_click_display = gold_click_sprite_scaled if counter >= 200000 else darken_surface(gold_click_sprite_scaled)
            diamond_click_display = diamond_click_sprite_scaled if counter >= 50000000 else darken_surface(diamond_click_sprite_scaled)
            platinum_click_display = platinum_click_sprite_scaled if counter >= 1000000000000 else darken_surface(platinum_click_sprite_scaled)
            uranium_click_display = uranium_click_sprite_scaled if counter >= 10000000000000 else darken_surface(uranium_click_sprite_scaled)

            # Очистка поверхности содержимого прокрутки
            scroll_content.fill((0, 0, 0, 0))  # Fill with transparent color

            # Calculate scroll offset with drag factor
            slider_range = max_y - min_y
            max_scroll_offset = scroll_content.get_height() - scrool_y
            virtual_max_scroll_offset = max_scroll_offset * drag_factor
            scroll_offset = (scrool_rectangle_pos[1] - min_y) / slider_range * virtual_max_scroll_offset

            # Рисуем объекты на поверхности содержимого прокрутки
            scroll_content.blit(icon_magazine, (magazin_pos[0], magazin_pos[1] - scroll_offset))
            scroll_content.blit(avto_clicer_display, (avto_clicer_pos[0], avto_clicer_pos[1] - scroll_offset))
            scroll_content.blit(iron_click_display, (iron_click_pos[0], iron_click_pos[1] - scroll_offset))
            scroll_content.blit(avto_clicer_2_display, (avto_clicer_2_pos[0], avto_clicer_2_pos[1] - scroll_offset))
            scroll_content.blit(silver_click_display, (silver_click_pos[0], silver_click_pos[1] - scroll_offset))
            scroll_content.blit(avto_clicer_3_display, (avto_clicer_3_pos[0], avto_clicer_3_pos[1] - scroll_offset))
            scroll_content.blit(avto_clicer_4_display, (avto_clicer_4_pos[0], avto_clicer_4_pos[1] - scroll_offset))
            scroll_content.blit(gold_click_display, (gold_click_pos[0], gold_click_pos[1] - scroll_offset))
            scroll_content.blit(diamond_click_display, (diamond_click_pos[0], diamond_click_pos[1] - scroll_offset))
            scroll_content.blit(platinum_click_display, (platinum_click_pos[0], platinum_click_pos[1] - scroll_offset))
            scroll_content.blit(uranium_click_display, (uranium_click_pos[0], uranium_click_pos[1] - scroll_offset))

            # Отображаем поверхность содержимого прокрутки на виртуальной поверхности
            virtual_surface.blit(scroll_content, (0, 0))

            virtual_surface.blit(scrool_rectangle, scrool_rectangle_pos)

            # Обновление масштаба и покачивания chill_guy
            if chill_guy_scale != chill_guy_target_scale:
                if chill_guy_scale < chill_guy_target_scale:
                    chill_guy_scale = min(chill_guy_scale + chill_guy_scale_speed, chill_guy_target_scale)
                else:
                    chill_guy_scale = max(chill_guy_scale - chill_guy_scale_speed, chill_guy_target_scale)

            wobble_phase += wobble_frequency * (1 / 60)  # Обновление фазы покачивания
            wobble_offset = wobble_amplitude * math.sin(wobble_phase)  # Вычисление смещения покачивания

            scaled_chill_guy_sprite = pygame.transform.scale(chill_guy_sprite, (int(chill_guy_x * chill_guy_scale), int(chill_guy_y * chill_guy_scale)))
            scaled_chill_guy_pos = (chill_guy_pos[0] - (scaled_chill_guy_sprite.get_width() - chill_guy_x) // 2, chill_guy_pos[1] - (scaled_chill_guy_sprite.get_height() - chill_guy_y) // 2 + wobble_offset)
            virtual_surface.blit(scaled_chill_guy_sprite, scaled_chill_guy_pos)
            
            # Отображение общего счета денег
            money_text = font.render(format_counter(counter), True, white)
            virtual_surface.blit(money_text, (910, 50))

            # Обработка автокликеров
            current_time = pygame.time.get_ticks()
            for start_time in auto_clicker_start_times:
                if current_time - start_time >= 1000:  # Интервал автокликера (1 секунда)
                    counter += 1
                    auto_clicker_start_times[auto_clicker_start_times.index(start_time)] = current_time  # Сбрасываем время старта

            # Обработка второго автокликера
            for start_time in auto_clicker_2_start_times:
                if current_time - start_time >= 1000:  # Интервал автокликера (1 секунда)
                    counter += 5000  # Увеличиваем счетчик на 10
                    auto_clicker_2_start_times[auto_clicker_2_start_times.index(start_time)] = current_time  # Сбрасываем время старта

            # Обработка третьего автокликера
            for start_time in auto_clicker_3_start_times:
                if current_time - start_time >= 1000:  # Интервал автокликера (1 секунда)
                    counter += 150000
                    auto_clicker_3_start_times[auto_clicker_3_start_times.index(start_time)] = current_time  # Сбрасываем время старта

            # Обработка четвертого автокликера
            for start_time in auto_clicker_4_start_times:
                if current_time - start_time >= 1000:  # Интервал автокликера (1 секунда)
                    counter += 1000000 
                    auto_clicker_4_start_times[auto_clicker_4_start_times.index(start_time)] = current_time  # Сбрасываем время старта

        # Отображаем плюс, если нужно
        if draw_plus:
            font = pygame.font.Font("assets/PF Reminder Pro Bold.otf", 100)
            text_plus = font.render(str(plus) + "+", True, red)

            # Вычисляем координаты для размещения текста в центре
            text_rect = text_plus.get_rect()
            text_rect.center = mouse_pos  # Устанавливаем центр текста в позицию мыши

            # Применяем прозрачность (alpha-канал)
            text_plus.set_alpha(alpha)

            # Отображаем текст
            virtual_surface.blit(text_plus, text_rect.topleft)

            # Проверяем, прошло ли 5 секунд
            if pygame.time.get_ticks() - plus_timer_start > 500:  # 5000 миллисекунд = 5 секунд
                # Плавно уменьшаем альфа-канал (прозрачность)
                if alpha > 0:
                    alpha -= 5  # Уменьшаем на 5 единиц
                else:
                    draw_plus = False  # Прекращаем отображать плюс
                    plus = 0  # Обнуляем переменную plus

        # Масштабируем экран после того, как все элементы отрисованы
        scaled_surface = pygame.transform.scale(virtual_surface, current_size)
        screen.blit(scaled_surface, (0, 0))

        # Обновление экрана
        pygame.display.flip()

        # Ограничение частоты кадров
        clock.tick(60)  # 60 FPS


# Запуск основного цикла
running = True

if __name__ == "__main__":
    main()
