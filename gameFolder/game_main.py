import pygame
from sys import exit




class Player(pygame.sprite.Sprite):
    def __init__(self, bullet_group):
        super().__init__()

        #Player
        self.gravity = 0
        

        #Player Animation Frames
        player_walk1 = pygame.image.load('pygame_2d/gameFolder/graphics/spaceman/frame1.png').convert_alpha()
        player_walk2 = pygame.image.load('pygame_2d/gameFolder/graphics/spaceman/frame2.png').convert_alpha()
        player_walk3 = pygame.image.load('pygame_2d/gameFolder/graphics/spaceman/frame3.png').convert_alpha()
        player_walk4 = pygame.image.load('pygame_2d/gameFolder/graphics/spaceman/frame4.png').convert_alpha()
        player_walk5 = pygame.image.load('pygame_2d/gameFolder/graphics/spaceman/frame5.png').convert_alpha()
        player_jump = pygame.image.load('pygame_2d/gameFolder/graphics/spaceman/jump3.png').convert_alpha()

        self.player_walk_frames = [player_walk1,player_walk2, player_walk3, player_walk4, player_walk5]
        self.player_jump = player_jump

        self.player_walk_index = 0
        self.image = self.player_walk_frames[self.player_walk_index]
        self.rect = self.image.get_rect(midbottom = (40,300))

        self.player_moving = False
        self.facing_right = True

        self.bullet_group = bullet_group
        self.player_health = 100
        
#
        self.jump_sound = pygame.mixer.Sound('pygame_2d/gameFolder/sound/jump_sound.mp3')
        self.jump_sound.set_volume(0.3)

    def playerInput(self):
        keys = pygame.key.get_pressed()

        if (keys[pygame.K_SPACE] and self.rect.bottom >= 300):
            self.gravity -= 10
            self.player_walk_frames[int(self.player_walk_index)]
            self.player_moving = True
            self.jump_sound.play()
        elif (keys[pygame.K_a]):
            self.rect.x -= 5
            self.player_moving = True
            self.facing_right = False
        elif (keys[pygame.K_d]):
            self.rect.x += 5
            self.player_moving = True
            self.facing_right = True
        elif (keys[pygame.K_e]):
            self.player_health = min(self.player_health + 10, 100)
        else:
            self.player_moving = False



#Controls player gravity, increases y value until to the floor(300)
    def playerGravity(self):
        self.gravity += .2
        self.rect.y += self.gravity
        if (self.rect.bottom >= 300):
            self.rect.bottom = 300


#Controls the damage enemy does to players
    def player_damage(self):
        self.player_health -= 10
        if (self.player_health == 0):
            print("Game Over")
#            pygame.quit()
#            exit()


#Controls player animaition
    def player_anim(self):
        if (self.rect.bottom < 280):
                self.image = self.player_jump
        else:
            if self.player_moving:
                self.player_walk_index += .3
                if (self.player_walk_index >= len(self.player_walk_frames)):
                    self.player_walk_index = 0
            else:
                self.image = self.player_walk_frames[1]
            self.image = self.player_walk_frames[int(self.player_walk_index)]

        if not self.facing_right:
            self.image = pygame.transform.flip(self.image,True,False)


#Function for health bar untop player head
    def health_bar(self,window):
        bar_width = 40
        bar_height = 10

        bar_x = self.rect.centerx - bar_width //2
        bar_y = self.rect.top - 15

        health_ratio = self.player_health/100

        pygame.draw.rect(window,(80,80,80), (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(window, (255,0,0), (bar_x, bar_y, int(bar_width * health_ratio), bar_height))


#Update function to run functions in loop
    def update(self):
        self.playerGravity()
        self.playerInput()
        self.player_anim()


class Bullet(pygame.sprite.Sprite):
    def __init__(self,x,y,player,bullet_group,enemy_group):
        super().__init__()
#Bullet limited to 1000 pixels across screen
        self.range = 1000
        
        if (player.facing_right):
            self.velocity = 15
            self.image = pygame.transform.scale(pygame.image.load('pygame_2d/gameFolder/graphics/bullet.png').convert_alpha(),(30,14))

#Flips bullet to march player direction
        else:
            self.velocity = -15
            self.image = pygame.transform.scale(pygame.transform.flip(pygame.image.load('pygame_2d/gameFolder/graphics/bullet.png').convert_alpha(),True,False),(30,14))

        self.rect = self.image.get_rect(center = (x,y))
        self.starting_x = x
        bullet_group.add(self)
        self.enemy_group = enemy_group

    def enemyHit(self):

        global game_active, game_Win
        hits = pygame.sprite.spritecollide(self,self.enemy_group,dokill=False)
        for enemy in hits:
            enemy.health -= 100
            print(f"Hit Detected : {enemy.health} ")

            if enemy.health <= 0:
                game_Win = True
                game_active = False
                enemy.kill()                
            self.kill()

            break

#Update function to run functions in loop
    def update(self):
        self.rect.x += self.velocity
        if (abs(self.rect.x - self.starting_x) > self.range):
            self.kill()

        self.enemyHit()


#Enemy Class
class Enemy(pygame.sprite.Sprite):
    def __init__(self,player_group):
        super().__init__()

#Enemy Walk frames 
        alien_frame1 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_Idle.png').convert_alpha()
        alien_walk1 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk0.png').convert_alpha()
        alien_walk2 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk1.png').convert_alpha()
        alien_walk3 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk2.png').convert_alpha()
        alien_walk4 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk3.png').convert_alpha()
        alien_walk5 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk4.png').convert_alpha()
        alien_walk6 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk5.png').convert_alpha()
        alien_walk7 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk6.png').convert_alpha()
        alien_walk8 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk7.png').convert_alpha()
        alien_walk9 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk8.png').convert_alpha()
        alien_walk10 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_walk9.png').convert_alpha()


#Enemy attack frames
        alien_attack1 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack1.png').convert_alpha()
        alien_attack2 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack2.png').convert_alpha()
        alien_attack3 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack3.png').convert_alpha()
        alien_attack4 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack4.png').convert_alpha()
        alien_attack5 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack5.png').convert_alpha()
        alien_attack6 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack6.png').convert_alpha()
        alien_attack7 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack7.png').convert_alpha()
        alien_attack8 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack8.png').convert_alpha()
        alien_attack9 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack9.png').convert_alpha()
        alien_attack10 = pygame.image.load('pygame_2d/gameFolder/graphics/Enemy/troll_attack/troll_attack10.png').convert_alpha()



     
        self.alien_frames = [alien_walk1,alien_walk2,alien_walk3,alien_walk4,alien_walk5,alien_walk6,alien_walk7,alien_walk8,alien_walk9,alien_walk10]
        self.alien_frames_index = 0

        self.alien_attack_frames = [alien_attack1,alien_attack2,alien_attack3,alien_attack4,alien_attack5,alien_attack6,alien_attack7,alien_attack8,alien_attack9,alien_attack10]
        self.alien_attack_reach = False

        self.alien_idle = alien_frame1
        self.alien_moving = False
        
        self.image = self.alien_frames[self.alien_frames_index]
        self.image = pygame.transform.scale(pygame.transform.flip((self.image),True,False),(700,400))
        self.rect = self.image.get_rect(midbottom = (700,320))
        self.player_group = player_group
        self.health = 500
        self.attack_distance = 80
        self.orc_sound = pygame.mixer.Sound('pygame_2d/gameFolder/sound/orc_sound.wav')
        self.orc_sound.set_volume(.3)


#Function for enemy animation
    def enemy_anim(self):
        player = self.player_group.sprite


#Control enemy animation speed 
        if self.alien_moving:
            self.alien_frames_index += 0.3
            if(self.alien_frames_index >= len(self.alien_frames)):
                self.alien_frames_index = 0

            frames = self.alien_frames[int(self.alien_frames_index)]
        else:
            self.alien_frames_index += 0.3
            if(self.alien_frames_index >= len(self.alien_frames)):
                self.alien_frames_index = 0
            frames = self.alien_attack_frames[int(self.alien_frames_index)]
            self.orc_sound.play()
            
            attack = int(self.alien_frames_index)
            if (attack == 8):
                player.player_damage()
        self.image = pygame.transform.scale(pygame.transform.flip(frames, True, False),(700, 400))
        self.rect = self.image.get_rect(midbottom=(self.rect.centerx, self.rect.bottom))



#Function for enemy movement
    def enemy_movement(self):
        player = self.player_group.sprite
        distance = abs(self.rect.x - player.rect.x)
#Enemy moves to player as long as the player isnt with a specified attack range 
        if(distance > self.attack_distance):
#Controls movement to the right
            if (self.rect.x > player.rect.x):
                self.rect.x -= 2
#Control movement to the left
            else:
                self.rect.x += 2
            self.alien_moving = True
            self.alien_attack_reach = False
        else:
            self.alien_attack_reach = True
            self.alien_moving = False

#Update function to run functions in loop
    def update(self):
        self.enemy_movement()
        self.enemy_anim()
        

#Game Start Screen
def gameStart(game_active,game_start):



    space_surf = pygame.image.load('pygame_2d/gameFolder/graphics/Game Screen/space_back.jpg')
    space_surf = pygame.transform.smoothscale(space_surf, (1000,600))
    space_rect = space_surf.get_rect(midbottom = (400,300))

    font = pygame.font.Font('pygame_2d/gameFolder/graphics/Fonts/UltronRegular-ARwBM.ttf', 50)
    gameStart_text = font.render('Press G To Start', True, 'Red')
    gameStart_rect = gameStart_text.get_rect(midbottom = (400,350))

    inStart_text = font.render('f-Shoot ' \
    'A-Left ' \
    'D-Right ' \
    'Spacebar-Jump', True, 'Red')
    inStart_rect = inStart_text.get_rect(midbottom = (400,390))

    window.blit(space_surf,space_rect)
    window.blit(gameStart_text, gameStart_rect)
    window.blit(inStart_text, inStart_rect)


    keys = pygame.key.get_pressed()
    if(keys[pygame.K_g]):
        game_active = True
        game_start = False
    return game_start, game_active


#Game Over screen
def gameOver(game_active, game_start):

    gameOver_surf = pygame.image.load('pygame_2d/gameFolder/graphics/Game Screen/game_over.jpg')
    gameOver_rect = gameOver_surf.get_rect(midbottom = (400,300))

    window.fill('Black')
    window.blit(gameOver_surf,gameOver_rect)
    font = pygame.font.Font('pygame_2d/gameFolder/graphics/Fonts/UltronRegular-ARwBM.ttf', 60)
    gameOver_text = font.render('Press R to Restart', True, 'Red')
    gameOver_rect = gameOver_text.get_rect(midbottom = (400,350))

    gameHelp_text = font.render('Press E to Heal', True, 'Red')
    gameHelp_rect = gameOver_text.get_rect(midbottom = (400,390))

    window.blit(gameOver_text, gameOver_rect)
    window.blit(gameHelp_text,gameHelp_rect)

    keys = pygame.key.get_pressed()
    if(keys[pygame.K_r]):
        pygame.mixer.music.stop()
        player.sprite.player_health = 100
        player.sprite.rect.x = 0
        enemy.sprite.rect.x = 600
        game_start = True 
        pygame.mixer.music.play()
    return game_active,game_start


#Game Win Screen
def gameWin():
    global game_active, game_start,game_Win
    font = pygame.font.Font('pygame_2d/gameFolder/graphics/Fonts/UltronRegular-ARwBM.ttf', 60)
    winScreen_surf = pygame.image.load('pygame_2d/gameFolder/graphics/Game Screen/winScreen.jpg')
    winScreen_rect = winScreen_surf.get_rect(midbottom = (400,400))

    window.fill('Black')
    window.blit(winScreen_surf, winScreen_rect)





pygame.init()
window = pygame.display.set_mode((800,400))
pygame.display.set_caption('Lost Eden')
clock=pygame.time.Clock()

#Game SFX
pygame.mixer.music.load('pygame_2d/gameFolder/sound/Zambolino - Go On (freetouse.com).mp3')
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play()
gun_sound = pygame.mixer.Sound('pygame_2d/gameFolder/sound/gun_sound (cut).mp3')



#Environment Terrain
forest_surface = pygame.image.load('pygame_2d/gameFolder/graphics/alienPlanet.png').convert_alpha()
forest_rect = forest_surface.get_rect(midbottom = (800,400))


#Bullet Group
bullet = pygame.sprite.Group()


#Player Group 
player = pygame.sprite.GroupSingle()
player.add(Player(bullet))




#Enemy Group 
enemy = pygame.sprite.GroupSingle()
enemy.add(Enemy(player))


#Variables to control the game over, game win and the main game loop
game_active = True
game_start = True
game_Win = False


#Game Loop 
while True: 
    for event in pygame.event.get():
        if (event.type == pygame.QUIT):
            game_active = False
            pygame.quit()
            exit()


#Button to shoot 
        if (event.type == pygame.KEYDOWN):
            if(event.key == pygame.K_f):
                player_sprite = player.sprite
#Used to change direction of the bullets with the players direction               
                right = player_sprite.facing_right
                if (right):
                    gun_sound.play()
                    Bullet(player_sprite.rect.centerx +40,player_sprite.rect.centery - 10,player_sprite,bullet, enemy)
                else:
                    gun_sound.play()
                    Bullet(player_sprite.rect.centerx -40,player_sprite.rect.centery - 10,player_sprite,bullet,enemy)

#If the player dies the game loop stops
        if player.sprite.player_health <= 0: 
            game_active = False


#Game start screen 
    if game_start: 
        game_active,game_start = gameStart(game_active,game_start)




#Main game
    elif game_active:
        window.blit(forest_surface, forest_rect)


        player.update()
        player.draw(window)
        player.sprite.health_bar(window)


        bullet.update()
        bullet.draw(window)
        

        enemy.update()
        enemy.draw(window)
#The Win Screen
    elif game_Win:
        gameWin()
#Game Over Screen
    else:
        pygame.mixer.music.fadeout(2000)
        game_active,game_start = gameOver(game_active,game_start)



    pygame.display.update()
    clock.tick(60)


