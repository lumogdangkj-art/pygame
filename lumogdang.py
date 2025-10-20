import pygame
import random
import math

# Initialize Pygame
pygame.init()

# Game constants
WIDTH = 1000
HEIGHT = 700
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
GRAY = (128, 128, 128)
DARK_BLUE = (0, 0, 139)
LIGHT_BLUE = (173, 216, 230)
DARK_GREEN = (0, 100, 0)
GOLD = (255, 215, 0)

# Create screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Card Flipping Game - Flip 1 to 10 in Order")
clock = pygame.time.Clock()

# --- Menu UI ---
class MenuButton:
    def __init__(self, x, y, width, height, text):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text

    def is_hovered(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

    def is_clicked(self, mouse_pos):
        return self.is_hovered(mouse_pos)

    def draw(self):
        mouse_pos = pygame.mouse.get_pos()
        hovered = self.is_hovered(mouse_pos)
        base_color = (30, 120, 240)
        hover_color = (60, 160, 255)
        border_color = (255, 255, 255)
        color = hover_color if hovered else base_color
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, border_color, self.rect, 2, border_radius=10)
        font = pygame.font.Font(None, 40)
        text_surf = font.render(self.text, True, (255, 255, 255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

def draw_start_menu(show_help):
    # Background gradient (reuse style similar to game)
    for y in range(HEIGHT):
        color_ratio = y / HEIGHT
        r = int(10 + (30 - 10) * color_ratio)
        g = int(20 + (50 - 20) * color_ratio)
        b = int(40 + (80 - 40) * color_ratio)
        pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))

    # Title with glow
    font_large = pygame.font.Font(None, 72)
    title_text = font_large.render("Card Flipping Game", True, (255, 255, 255))
    for offset in [(3, 3), (-3, -3), (3, -3), (-3, 3)]:
        glow = font_large.render("Card Flipping Game", True, (100, 150, 255))
        screen.blit(glow, (WIDTH // 2 - title_text.get_width() // 2 + offset[0], 120 + offset[1]))
    screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 120))

    # Subtitle
    font_small = pygame.font.Font(None, 36)
    subtitle = font_small.render("Flip cards numbered 1 to 10 in order!", True, (255, 255, 180))
    screen.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, 180))

    # Draw buttons
    play_button.draw()
    help_button.draw()

    if show_help:
        # Help overlay
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        panel_width = min(800, WIDTH - 80)
        panel_height = min(420, HEIGHT - 120)
        panel_x = (WIDTH - panel_width) // 2
        panel_y = (HEIGHT - panel_height) // 2
        panel_rect = pygame.Rect(panel_x, panel_y, panel_width, panel_height)
        pygame.draw.rect(screen, (20, 20, 20), panel_rect, border_radius=12)
        pygame.draw.rect(screen, (100, 150, 255), panel_rect, 3, border_radius=12)

        font_h = pygame.font.Font(None, 56)
        help_title = font_h.render("How to Play", True, (255, 255, 255))
        screen.blit(help_title, (panel_x + (panel_width - help_title.get_width()) // 2, panel_y + 20))

        font_body = pygame.font.Font(None, 32)
        lines = [
            "- Goal: Flip cards 1 through 10 in ascending order.",
            "- Click a card to reveal it.",
            "- Correct picks turn golden and advance the sequence.",
            "- Wrong picks briefly reveal, then all cards reset.",
            "- HUD shows Next number, Score, Moves, and Wrong attempts.",
            "- Press R to restart, ESC to quit at any time.",
        ]
        y = panel_y + 100
        for line in lines:
            surf = font_body.render(line, True, (230, 230, 230))
            screen.blit(surf, (panel_x + 30, y))
            y += 40

        hint = pygame.font.Font(None, 28).render("Press ESC or click outside to close", True, (200, 200, 200))
        screen.blit(hint, (panel_x + (panel_width - hint.get_width()) // 2, panel_y + panel_height - 40))

# Create menu buttons after screen is set up
button_width = 240
button_height = 64
play_button = MenuButton(WIDTH // 2 - button_width // 2, 260, button_width, button_height, "Play")
help_button = MenuButton(WIDTH // 2 - button_width // 2, 340, button_width, button_height, "Help")

# Sound effects
def play_flip_sound():
    """Create and play a card flip sound effect"""
    try:
        import numpy as np
        sample_rate = 22050
        duration = 0.1
        frames = int(sample_rate * duration)
        arr = np.zeros((frames, 2), dtype=np.int16)
        
        for i in range(frames):
            wave = 2000 * math.sin(300 * 2 * math.pi * i / sample_rate) * (1 - i / frames)
            arr[i] = [int(wave), int(wave)]
        
        sound = pygame.sndarray.make_sound(arr)
        sound.play()
    except Exception as e:
        pass

def play_correct_sound():
    """Create and play a correct sequence sound effect"""
    try:
        import numpy as np
        sample_rate = 22050
        duration = 0.2
        frames = int(sample_rate * duration)
        arr = np.zeros((frames, 2), dtype=np.int16)
        
        for i in range(frames):
            wave = 1500 * math.sin(500 * 2 * math.pi * i / sample_rate) * (1 - i / frames)
            arr[i] = [int(wave), int(wave)]
        
        sound = pygame.sndarray.make_sound(arr)
        sound.play()
    except Exception as e:
        pass

def play_wrong_sound():
    """Create and play a wrong sequence sound effect"""
    try:
        import numpy as np
        sample_rate = 22050
        duration = 0.3
        frames = int(sample_rate * duration)
        arr = np.zeros((frames, 2), dtype=np.int16)
        
        for i in range(frames):
            wave = 1000 * math.sin(200 * 2 * math.pi * i / sample_rate) * (1 - i / frames)
            arr[i] = [int(wave), int(wave)]
        
        sound = pygame.sndarray.make_sound(arr)
        sound.play()
    except Exception as e:
        pass

def play_victory_sound():
    """Create and play a victory sound effect"""
    try:
        import numpy as np
        sample_rate = 22050
        duration = 0.5
        frames = int(sample_rate * duration)
        arr = np.zeros((frames, 2), dtype=np.int16)
        
        for i in range(frames):
            wave = 2000 * math.sin(400 * 2 * math.pi * i / sample_rate) * (1 - i / frames)
            arr[i] = [int(wave), int(wave)]
        
        sound = pygame.sndarray.make_sound(arr)
        sound.play()
    except Exception as e:
        pass

# Card class
class Card:
    def __init__(self, x, y, number):
        self.x = x
        self.y = y
        self.width = 80
        self.height = 100
        self.number = number
        self.is_flipped = False
        self.is_matched = False
        self.flip_animation = 0
        self.flip_duration = 10
        self.glow_effect = 0
        self.pulse_effect = 0
        
    def flip(self):
        if not self.is_matched:
            self.is_flipped = True
            self.flip_animation = 0
            play_flip_sound()
            return True
        return False
    
    def update(self):
        # Update flip animation
        if self.flip_animation < self.flip_duration:
            self.flip_animation += 1
        
        # Update glow effect for matched cards
        if self.is_matched:
            self.glow_effect += 1
            self.pulse_effect += 0.1
    
    def draw(self):
        # Calculate flip animation progress
        flip_progress = self.flip_animation / self.flip_duration if self.flip_duration > 0 else 1
        
        # Draw card background
        card_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        if self.is_matched:
            # Matched cards - golden with glow effect
            glow_color = (255, 215, 0)  # Gold
            base_color = (255, 255, 200)  # Light gold
            
            # Glow effect
            for i in range(5, 0, -1):
                alpha = 50 - i * 8
                glow_surface = pygame.Surface((self.width + i*4, self.height + i*4), pygame.SRCALPHA)
                pygame.draw.rect(glow_surface, (*glow_color, alpha), (0, 0, self.width + i*4, self.height + i*4), border_radius=8)
                screen.blit(glow_surface, (self.x - i*2, self.y - i*2))
            
            # Card background with gradient effect
            pygame.draw.rect(screen, base_color, card_rect, border_radius=8)
            pygame.draw.rect(screen, glow_color, card_rect, 3, border_radius=8)
            
            # Draw number with shadow
            font_size = max(24, int(self.width * 0.6))  # Proportional font size
            font = pygame.font.Font(None, font_size)
            text = font.render(str(self.number), True, (50, 50, 50))  # Shadow
            text_rect = text.get_rect(center=(self.x + self.width//2 + 2, self.y + self.height//2 + 2))
            screen.blit(text, text_rect)
            
            text = font.render(str(self.number), True, (200, 100, 0))  # Main text
            text_rect = text.get_rect(center=(self.x + self.width//2, self.y + self.height//2))
            screen.blit(text, text_rect)
            
        elif self.is_flipped:
            # Face up - show number with animation
            if flip_progress < 1:
                # Animate flip
                scale = abs(math.sin(flip_progress * math.pi))
                scaled_width = int(self.width * scale)
                if scaled_width > 0:
                    center_x = self.x + self.width // 2
                    flip_rect = pygame.Rect(center_x - scaled_width // 2, self.y, scaled_width, self.height)
                    pygame.draw.rect(screen, WHITE, flip_rect, border_radius=6)
                    pygame.draw.rect(screen, (50, 150, 255), flip_rect, 2, border_radius=6)
            else:
                # Fully flipped - show number with pulsing effect
                pulse = 1 + 0.05 * math.sin(pygame.time.get_ticks() * 0.01)
                width = int(self.width * pulse)
                height = int(self.height * pulse)
                offset_x = (self.width - width) // 2
                offset_y = (self.height - height) // 2
                
                # Card with glow
                glow_color = (100, 200, 255)
                for i in range(3, 0, -1):
                    alpha = 30 - i * 8
                    glow_surface = pygame.Surface((width + i*2, height + i*2), pygame.SRCALPHA)
                    pygame.draw.rect(glow_surface, (*glow_color, alpha), (0, 0, width + i*2, height + i*2), border_radius=6)
                    screen.blit(glow_surface, (self.x + offset_x - i, self.y + offset_y - i))
                
                pygame.draw.rect(screen, WHITE, (self.x + offset_x, self.y + offset_y, width, height), border_radius=6)
                pygame.draw.rect(screen, (50, 150, 255), (self.x + offset_x, self.y + offset_y, width, height), 2, border_radius=6)
                
                # Draw number with shadow
                font_size = max(20, int(self.width * 0.5))  # Proportional font size
                font = pygame.font.Font(None, font_size)
                text = font.render(str(self.number), True, (100, 100, 100))  # Shadow
                text_rect = text.get_rect(center=(self.x + self.width//2 + 1, self.y + self.height//2 + 1))
                screen.blit(text, text_rect)
                
                text = font.render(str(self.number), True, (0, 100, 200))  # Main text
                text_rect = text.get_rect(center=(self.x + self.width//2, self.y + self.height//2))
                screen.blit(text, text_rect)
        else:
            # Face down card with enhanced design
            self.draw_face_down()
    
    def draw_face_down(self):
        """Draw the face-down card with enhanced graphics"""
        card_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        
        # Gradient effect
        for i in range(self.height):
            color_ratio = i / self.height
            r = int(20 + (60 - 20) * color_ratio)
            g = int(40 + (100 - 40) * color_ratio)
            b = int(120 + (180 - 120) * color_ratio)
            pygame.draw.line(screen, (r, g, b), (self.x, self.y + i), (self.x + self.width, self.y + i))
        
        # Border with gradient
        pygame.draw.rect(screen, (100, 150, 255), card_rect, 2, border_radius=8)
        
        # Decorative pattern - proportional to card size
        center_x, center_y = self.x + self.width//2, self.y + self.height//2
        
        # Calculate proportional sizes
        outer_radius = max(15, int(self.width * 0.3))
        middle_radius = max(10, int(self.width * 0.22))
        inner_radius = max(6, int(self.width * 0.15))
        core_radius = max(4, int(self.width * 0.1))
        
        # Outer ring
        pygame.draw.circle(screen, (80, 130, 200), (center_x, center_y), outer_radius, 2)
        # Middle ring
        pygame.draw.circle(screen, (120, 170, 220), (center_x, center_y), middle_radius, 2)
        # Inner pattern
        pygame.draw.circle(screen, (150, 190, 240), (center_x, center_y), inner_radius)
        pygame.draw.circle(screen, (100, 150, 255), (center_x, center_y), core_radius)
        
        # Corner decorations - proportional
        corner_size = max(4, int(self.width * 0.1))
        corner_offset = max(3, int(self.width * 0.06))
        corners = [(self.x + corner_offset, self.y + corner_offset), 
                  (self.x + self.width - corner_offset, self.y + corner_offset),
                  (self.x + corner_offset, self.y + self.height - corner_offset), 
                  (self.x + self.width - corner_offset, self.y + self.height - corner_offset)]
        for corner_x, corner_y in corners:
            pygame.draw.circle(screen, (120, 170, 220), (corner_x, corner_y), corner_size//2)
    
    def is_clicked(self, mouse_x, mouse_y):
        return (self.x <= mouse_x <= self.x + self.width and 
                self.y <= mouse_y <= self.y + self.height)

# Game class
class FlipGame:
    def __init__(self):
        self.cards = []
        self.current_sequence = 1
        self.score = 0
        self.moves = 0
        self.game_over = False
        self.victory = False
        self.start_time = pygame.time.get_ticks()
        self.victory_time = 0
        self.wrong_attempts = 0
        self.reset_timer = 0
        self.create_cards()
        
    def create_cards(self):
        # Create cards numbered 1-10
        card_numbers = list(range(1, 11))
        random.shuffle(card_numbers)
        
        # Calculate proportional card size and spacing
        card_width = WIDTH // 8  # Proportional to screen width
        card_height = int(card_width * 1.25)  # Maintain aspect ratio
        card_spacing_x = card_width + 20  # Space between cards
        card_spacing_y = card_height + 30  # Space between rows
        
        # Center the grid
        cards_per_row = 5
        total_grid_width = (cards_per_row - 1) * card_spacing_x + card_width
        total_grid_height = (2 - 1) * card_spacing_y + card_height  # 2 rows
        
        start_x = (WIDTH - total_grid_width) // 2
        start_y = (HEIGHT - total_grid_height) // 2 + 50  # Offset for title
        
        for i, number in enumerate(card_numbers):
            row = i // cards_per_row
            col = i % cards_per_row
            x = start_x + col * card_spacing_x
            y = start_y + row * card_spacing_y
            
            # Create card with proportional size
            card = Card(x, y, number)
            card.width = card_width
            card.height = card_height
            self.cards.append(card)
    
    def handle_click(self, mouse_x, mouse_y):
        if self.game_over:
            return
        
        for card in self.cards:
            if card.is_clicked(mouse_x, mouse_y):
                if card.flip():
                    self.moves += 1
                    
                    if card.number == self.current_sequence:
                        # Correct card! Just mark as matched (no golden effect)
                        card.is_matched = True
                        self.current_sequence += 1
                        self.score += 10
                        play_correct_sound()
                        
                        # Check for victory
                        if self.current_sequence > 10:
                            self.victory = True
                            self.game_over = True
                            self.victory_time = pygame.time.get_ticks()
                            play_victory_sound()
                    else:
                        # Wrong card!
                        self.wrong_attempts += 1
                        play_wrong_sound()
                        
                        # Schedule cards to flip back after a delay
                        self.reset_timer = 30  # 30 frames delay
                
                break
    
    def reset_cards(self):
        """Reset all cards to face down"""
        for card in self.cards:
            card.is_flipped = False
            card.is_matched = False
            card.flip_animation = 0
        
        # Reset game state
        self.current_sequence = 1
    
    def update(self):
        for card in self.cards:
            card.update()
        
        # Handle reset timer
        if self.reset_timer > 0:
            self.reset_timer -= 1
            if self.reset_timer == 0:
                self.reset_cards()
    
    def draw(self):
        # Enhanced background with gradient
        for y in range(HEIGHT):
            color_ratio = y / HEIGHT
            r = int(10 + (30 - 10) * color_ratio)
            g = int(20 + (50 - 20) * color_ratio)
            b = int(40 + (80 - 40) * color_ratio)
            pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))
        
        # Add animated stars
        for i in range(50):
            star_x = (i * 37) % WIDTH
            star_y = (i * 23) % (HEIGHT - 200)
            star_brightness = max(50, int(100 + 155 * math.sin(pygame.time.get_ticks() * 0.001 + i)))
            pygame.draw.circle(screen, (star_brightness, star_brightness, star_brightness), (star_x, star_y), 1)
        
        # Draw title with glow effect
        font_large = pygame.font.Font(None, 56)
        title_text = font_large.render("Card Flipping Game", True, (255, 255, 255))
        
        # Title glow
        for offset in [(2, 2), (-2, -2), (2, -2), (-2, 2)]:
            glow_text = font_large.render("Card Flipping Game", True, (100, 150, 255))
            screen.blit(glow_text, (WIDTH // 2 - title_text.get_width() // 2 + offset[0], 20 + offset[1]))
        
        screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 20))
        
        # Draw instructions with enhanced styling
        font_small = pygame.font.Font(None, 28)
        instructions = font_small.render("Flip cards numbered 1 to 10 in order!", True, (255, 255, 100))
        
        # Instruction background
        inst_rect = pygame.Rect(WIDTH // 2 - instructions.get_width() // 2 - 10, 60 - 5, instructions.get_width() + 20, instructions.get_height() + 10)
        pygame.draw.rect(screen, (0, 0, 0, 100), inst_rect, border_radius=5)
        pygame.draw.rect(screen, (255, 255, 100), inst_rect, 2, border_radius=5)
        
        screen.blit(instructions, (WIDTH // 2 - instructions.get_width() // 2, 60))
        
        # Draw cards
        for card in self.cards:
            card.draw()
        
        # Draw enhanced UI with panels
        font = pygame.font.Font(None, 32)
        
        # Left panel - moved up
        left_panel = pygame.Rect(10, 80, 200, 140)
        pygame.draw.rect(screen, (0, 0, 0, 150), left_panel, border_radius=10)
        pygame.draw.rect(screen, (100, 150, 255), left_panel, 2, border_radius=10)
        
        # Current sequence with glow
        sequence_text = font.render(f"Next: {self.current_sequence}", True, (0, 255, 0))
        for offset in [(1, 1), (-1, -1)]:
            glow_text = font.render(f"Next: {self.current_sequence}", True, (0, 150, 0))
            screen.blit(glow_text, (25 + offset[0], 90 + offset[1]))
        screen.blit(sequence_text, (25, 90))
        
        # Score
        score_text = font.render(f"Score: {self.score}", True, (255, 255, 255))
        screen.blit(score_text, (25, 120))
        
        # Moves
        moves_text = font.render(f"Moves: {self.moves}", True, (255, 255, 255))
        screen.blit(moves_text, (25, 150))
        
        # Wrong attempts
        wrong_text = font.render(f"Wrong: {self.wrong_attempts}", True, (255, 100, 100))
        screen.blit(wrong_text, (25, 180))
        
        # Right panel - moved up
        right_panel = pygame.Rect(WIDTH - 210, 80, 200, 80)
        pygame.draw.rect(screen, (0, 0, 0, 150), right_panel, border_radius=10)
        pygame.draw.rect(screen, (100, 150, 255), right_panel, 2, border_radius=10)
        
        # Timer
        if not self.game_over:
            elapsed_time = (pygame.time.get_ticks() - self.start_time) // 1000
            timer_text = font.render(f"Time: {elapsed_time}s", True, (255, 255, 255))
            screen.blit(timer_text, (WIDTH - 190, 100))
            
            # Progress bar
            progress = min(self.current_sequence - 1, 10) / 10
            bar_width = 160
            bar_height = 20
            bar_x = WIDTH - 190
            bar_y = 130
            
            # Background
            pygame.draw.rect(screen, (50, 50, 50), (bar_x, bar_y, bar_width, bar_height), border_radius=10)
            # Progress
            pygame.draw.rect(screen, (0, 255, 0), (bar_x, bar_y, int(bar_width * progress), bar_height), border_radius=10)
            # Border
            pygame.draw.rect(screen, (100, 150, 255), (bar_x, bar_y, bar_width, bar_height), 2, border_radius=10)
        
        # Game over screen
        if self.game_over:
            if self.victory:
                # Enhanced victory screen
                overlay = pygame.Surface((WIDTH, HEIGHT))
                overlay.set_alpha(180)
                overlay.fill((0, 0, 0))
                screen.blit(overlay, (0, 0))
                
                # Victory effects - sparkles
                for i in range(20):
                    sparkle_x = WIDTH // 2 + (i * 50) % 400 - 200
                    sparkle_y = HEIGHT // 2 + (i * 37) % 300 - 150
                    sparkle_brightness = int(200 + 55 * math.sin(pygame.time.get_ticks() * 0.005 + i))
                    pygame.draw.circle(screen, (sparkle_brightness, sparkle_brightness, 0), (sparkle_x, sparkle_y), 3)
                
                # Victory text with glow
                font_huge = pygame.font.Font(None, 84)
                victory_text = font_huge.render("VICTORY!", True, (255, 215, 0))
                
                # Glow effect
                for offset in [(3, 3), (-3, -3), (3, -3), (-3, 3)]:
                    glow_text = font_huge.render("VICTORY!", True, (100, 100, 0))
                    victory_rect = glow_text.get_rect(center=(WIDTH // 2 + offset[0], HEIGHT // 2 - 50 + offset[1]))
                    screen.blit(glow_text, victory_rect)
                
                victory_rect = victory_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
                screen.blit(victory_text, victory_rect)
                
                # Final stats with background
                final_time = (self.victory_time - self.start_time) // 1000
                stats_text = font.render(f"Completed in {final_time} seconds with {self.moves} moves!", True, (255, 255, 255))
                stats_rect = stats_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
                
                # Stats background
                stats_bg = pygame.Rect(stats_rect.x - 10, stats_rect.y - 5, stats_rect.width + 20, stats_rect.height + 10)
                pygame.draw.rect(screen, (0, 0, 0, 150), stats_bg, border_radius=5)
                pygame.draw.rect(screen, (255, 215, 0), stats_bg, 2, border_radius=5)
                
                screen.blit(stats_text, stats_rect)
                
                restart_text = font.render("Press R to restart or ESC to quit", True, (200, 200, 200))
                restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 80))
                screen.blit(restart_text, restart_rect)
            else:
                # Enhanced game over screen
                overlay = pygame.Surface((WIDTH, HEIGHT))
                overlay.set_alpha(180)
                overlay.fill((0, 0, 0))
                screen.blit(overlay, (0, 0))
                
                # Defeat effects - red lines
                for i in range(10):
                    line_x = (i * 80) % WIDTH
                    line_y = (i * 60) % HEIGHT
                    pygame.draw.line(screen, (255, 0, 0), (line_x, line_y), (line_x + 50, line_y + 30), 2)
                
                font_large = pygame.font.Font(None, 64)
                game_over_text = font_large.render("GAME OVER", True, (255, 100, 100))
                
                # Glow effect
                for offset in [(2, 2), (-2, -2)]:
                    glow_text = font_large.render("GAME OVER", True, (150, 0, 0))
                    game_over_rect = glow_text.get_rect(center=(WIDTH // 2 + offset[0], HEIGHT // 2 + offset[1]))
                    screen.blit(glow_text, game_over_rect)
                
                game_over_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
                screen.blit(game_over_text, game_over_rect)
                
                restart_text = font.render("Press R to restart or ESC to quit", True, (200, 200, 200))
                restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60))
                screen.blit(restart_text, restart_rect)

# Game variables
game = None  # Initialized after pressing Play
reset_timer = 0

# Main game loop
running = True
in_menu = True
show_help = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if in_menu:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and show_help:
                    show_help = False
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    if not show_help:
                        game = FlipGame()
                        in_menu = False
                        reset_timer = 0
                elif event.key == pygame.K_h:
                    show_help = not show_help
                elif event.key == pygame.K_ESCAPE and not show_help:
                    running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mx, my = pygame.mouse.get_pos()
                if show_help:
                    # Click outside help panel closes help
                    panel_width = min(800, WIDTH - 80)
                    panel_height = min(420, HEIGHT - 120)
                    panel_x = (WIDTH - panel_width) // 2
                    panel_y = (HEIGHT - panel_height) // 2
                    if not pygame.Rect(panel_x, panel_y, panel_width, panel_height).collidepoint((mx, my)):
                        show_help = False
                else:
                    if play_button.is_clicked((mx, my)):
                        game = FlipGame()
                        in_menu = False
                        reset_timer = 0
                    elif help_button.is_clicked((mx, my)):
                        show_help = True
        else:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    # Restart game
                    game = FlipGame()
                    reset_timer = 0
                elif event.key == pygame.K_ESCAPE:
                    running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    mouse_x, mouse_y = pygame.mouse.get_pos()
                    game.handle_click(mouse_x, mouse_y)
        
    
    if in_menu:
        draw_start_menu(show_help)
    else:
        # Update game
        game.update()
        
        # Draw everything
        game.draw()
    
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
