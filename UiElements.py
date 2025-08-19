import pygame
from game_setting import WIDTH, HEIGHT, WHITE, BLACK, GREEN, RED, GREY


class Button:
    def __init__(self, x, y, width, height, text, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 2)
        font = pygame.font.Font(None, 24)
        text = font.render(self.text, True, WHITE)
        screen.blit(text, (self.rect.x + 10, self.rect.y + 10))

    def update(self, text):
        self.text = text

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

class HealthBar:
    def __init__(self, x, y, width, height, max_health):
        self.rect = pygame.Rect(x, y, width, height)
        self.max_health = max_health
        self.current_health = max_health

    def draw(self, screen):
        # Calculate the width of the health bar based on the current health
        health_width = int(self.rect.width * (self.current_health / self.max_health))

        # Draw the health bar
        pygame.draw.rect(screen, GREEN, (self.rect.x, self.rect.y, health_width, self.rect.height))

        # Draw a red border around the health bar
        pygame.draw.rect(screen, RED, self.rect, 2)

        font = pygame.font.Font(None, 36)
        text = font.render(str(self.current_health) + "/" + str(self.max_health), True, GREY)
        screen.blit(text, (self.rect.x + 70, self.rect.y + 7))

    def update(self, new_health):
        self.current_health = new_health

class RightSideMenu:
    def __init__(self, font_size=24):
        self.x = WIDTH - 200
        self.y = 0
        self.width = 200
        self.height = HEIGHT
        self.text = ""
        self.font = pygame.font.Font(None, font_size)

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 0, 0), (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, WHITE, (self.x, self.y, self.width, self.height), 2)
        lines = self.text.split("\n")
        y = 10
        # Draw each line of text
        for line in lines:
            text_surface = self.font.render(line, True, WHITE)
            screen.blit(text_surface, (self.x + 10, y))
            y += self.font.size(line)[1] + 10

