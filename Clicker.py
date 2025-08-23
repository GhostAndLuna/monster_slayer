import pygame
import sys
import random
import os

import game_setting as gs

# Initialize Pygame
pygame.init()


# Create sprite class
class MonsterSprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        images = getRandMonsterSprites()
        self.images = images
        self.frame = 0
        self.rect = self.images[0].get_rect()

    def update(self):
        self.frame += 1
        if self.frame >= len(self.images):
            self.frame = 0
        self.image = self.images[self.frame]
class Monster():
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((50, 50))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.HEALTH = 10 * gs.CURRENTLEVEL + random.randint(1, 15)
        self.Healthbar = HealthBar(gs.WIDTH/3-100, gs.HEIGHT - 100, 200, 35, self.HEALTH)
        self.isMonsterDead = False
        self.sprite = MonsterSprite()

    def take_damage(self, dm):
        self.HEALTH -= dm 
        if self.HEALTH <= 0:
            self.isMonsterDead = True
        else:
            self.Healthbar.update(self.HEALTH)

    def take_dps_damage(self,dps):
        self.HEALTH -= dps
        if self.HEALTH <= 0:
            self.isMonsterDead = True
        else:
            self.Healthbar.update(self.HEALTH)          
class RightSideMenu:
    def __init__(self,font_size=24):
        self.x = gs.WIDTH - 200
        self.y = 0
        self.width = 200
        self.height = gs.HEIGHT
        self.text = gs.MENUTEXT
        self.font = pygame.font.Font(None, font_size)
    
    def draw(self, screen,):
        pygame.draw.rect(screen, (0, 0, 0), (self.x, self.y, self.width, self.height))
        pygame.draw.rect(screen, gs.WHITE, (self.x, self.y, self.width, self.height),2)
        lines = self.text.split("\n")
        y = 10
        # Draw each line of text
        for line in lines:

            text_surface = self.font.render(line, True, gs.WHITE)
            screen.blit(text_surface, (self.x + 10, y))
            y += self.font.size(line)[1] + 10

    def update(self):
        self.text ="Damage: "+str(gs.DAMAGE)+"\nDPS: "+str(gs.DPS)+"\n\nMonsters killed: "+str(gs.MONSTERKILLED) +"\n\nMoney: "+str(gs.MONEY)+""
        self.draw(screen)

class HealthBar:
    def __init__(self, x, y, width, height, max_health):
        self.rect = pygame.Rect(x, y, width, height)
        self.max_health = max_health
        self.current_health = max_health

    def draw(self, screen):
        # Calculate the width of the health bar based on the current health
        health_width = int(self.rect.width * (self.current_health / self.max_health))

        # Draw the health bar
        pygame.draw.rect(screen, gs.GREEN, (self.rect.x, self.rect.y, health_width, self.rect.height))

        # Draw a red border around the health bar
        pygame.draw.rect(screen, gs.RED, self.rect, 2)

        font = pygame.font.Font(None, 36)
        text = font.render(str(self.current_health)+"/"+str(self.max_health), True, gs.GREY)
        screen.blit(text, (self.rect.x + 70, self.rect.y + 7))


    def update(self, new_health):
        self.current_health = new_health
class Button:
    def __init__(self, x, y, width, height, text, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        pygame.draw.rect(screen, gs.WHITE, self.rect,2)
        font = pygame.font.Font(None, 24)
        text = font.render(self.text, True, gs.WHITE)
        screen.blit(text, (self.rect.x + 10, self.rect.y + 10))

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)
    
    def update(self, text):
        self.text = text
        self.draw(screen)
    


#FUNCTIONS -------------------------------------------------------------------------------------
def MonsterLoot():
    gs.MONSTERKILLED += 1
    # Calculate the reward based on the CURRENTLEVEL variable
    reward = int(10 * gs.CURRENTLEVEL ** 1.6)  # adjust the formula to your liking

    # Calculate the money earned
    gs.MONEY += random.randint(1, reward) * gs.CURRENTLEVEL

def gamerules():
    if gs.MONSTERKILLED % 10 == 0:
        gs.CURRENTLEVEL += 1
      

def BuyDamageUpgrade():
    if gs.MONEY >= gs.UPGRADECOST:
        gs.MONEY -= gs.UPGRADECOST
        gs.UPGRADECOST = round(gs.UPGRADECOST*1.5)
        gs.DAMAGE += 1
    else:
        print("Not enough money")

def BuyDPSUpgrade():
    if gs.MONEY >= gs.DPSUPGRADECOST:
        gs.MONEY -= gs.DPSUPGRADECOST
        gs.DPSUPGRADECOST = round(gs.DPSUPGRADECOST*2)
        gs.DPS += 1
    else:
        print("Not enough money")

def getRandMonsterSprites():
    images = []
    match (random.randint(1, 2)):
        case 1:   
            for file in os.listdir('monsterSprite/monster1'):
                if file.endswith('.png'):
                    images.append(pygame.transform.scale(pygame.image.load('monsterSprite\\monster1\\' + file), (200, 200)))
            return images
        case 2:
            for file in os.listdir('monsterSprite/monster2'):
                if file.endswith('.png'):
                    images.append(pygame.transform.scale(pygame.image.load('monsterSprite\\monster2\\' + file), (200, 200)))
            return images

#-----------------------------------------------------------------------------------------------
# Set up the display
screen = pygame.display.set_mode((gs.WIDTH, gs.HEIGHT))


# Create a button instance
btn_upgrade = Button(gs.WIDTH/3-200, gs.HEIGHT-50, 200, 50, "Upgrade:"+str(gs.UPGRADECOST)+"$", (0, 0, 0))
btn_attack = Button(gs.WIDTH/3, gs.HEIGHT-50, 200, 50, "Attack", (0, 0, 0))
btn_upgrade_dps = Button(gs.WIDTH/3+200, gs.HEIGHT-50, 250, 50, "Upgrade DPS :"+str(gs.DPSUPGRADECOST)+"$", (0, 0, 0))

menu = RightSideMenu()

current_monster = Monster(100, 100)
# Main loop
while True:
    # Handle events
    if current_monster == None:
        current_monster = Monster(100, 100)
        gamerules()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if btn_upgrade.is_clicked(event.pos):
                print("Button Upgrade clicked!")
                BuyDamageUpgrade()
                btn_upgrade.update("Upgrade:"+str(gs.UPGRADECOST)+"$")
                menu.update()
            elif btn_attack.is_clicked(event.pos):
                print("Button Damage clicked!")
                current_monster.take_damage(gs.DAMAGE)
            elif btn_upgrade_dps.is_clicked(event.pos):
                print("Button Upgrade DPS clicked!")
                BuyDPSUpgrade()
                btn_upgrade_dps.update("Upgrade DPS :"+str(gs.DPSUPGRADECOST)+"$")
                menu.update()

    # Check if the current monster is dead
    if current_monster.isMonsterDead:
                    current_monster = None
                    MonsterLoot()
                    menu.update()
    # Update the game state

   
    
    
    # Draw everything
    screen.fill((0, 0, 0))

    #Draw Backgroud
    screen.blit(pygame.transform.scale(pygame.image.load('background\\background1.png'), (gs.WIDTH, gs.HEIGHT)), (0, 0))

    btn_upgrade.draw(screen)
    btn_attack.draw(screen)
    btn_upgrade_dps.draw(screen)
    menu.draw(screen)

    if current_monster != None:
        current_monster.take_dps_damage(gs.DPS)
        current_monster.Healthbar.draw(screen)
        current_monster.sprite.update()
        screen.blit(current_monster.sprite.image, (gs.WIDTH/3-150, gs.HEIGHT/2 -120))

    # Update the display
    pygame.display.flip()
    pygame.time.Clock().tick(15)

