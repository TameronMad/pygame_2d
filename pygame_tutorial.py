import pygame
from sys import exit
from random import randint


class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/Player/player_walk_1.png').convert_alpha()
        self.rect = self.image.get_rect(midbottom = (200,300))
        self.gravity = 0

        player_walk1 = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/Player/player_walk_1.png').convert_alpha()
        player_walk2 = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/Player/player_walk_2.png').convert_alpha()
        self.player_jump = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/Player/jump.png').convert_alpha()
        self.player_walk = [player_walk1,player_walk2]
        self.player_walk_index = 0

        self.image = self.player_walk[self.player_walk_index]
        self.rect = self.image.get_rect(midbottom = (200,300))
        self.gravity = 0 

    def playerInput(self):
        keys = pygame.key.get_pressed()

        if (keys[pygame.K_SPACE] and self.rect.bottom >= 300):
            self.gravity = -20

    def applyGravity(self):
        self.gravity += 1
        self.rect.y += self.gravity
        if (self.rect.bottom > 300):
            self.rect.bottom = 300

    def anim_state(self):
        if (self.rect.bottom < 300):
            self.image = self.player_jump
        else :
            self.player_walk_index += 0.1
            if (self.player_walk_index >= len(self.player_walk)):
                self.player_walk_index = 0
            self.image = self.player_walk[int(self.player_walk_index)]

    def update(self):
        self.playerInput()
        self.applyGravity()
        self.anim_state()



class Obstacle(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        if (type == 'Fly'):
            fly_frame1 = pygame.image.load('pygame_2d/UltimatePygameIntro/graphics/Fly/Fly1.png').convert_alpha()
            fly_frame2 = pygame.image.load('pygame_2d/UltimatePygameIntro/graphics/Fly/Fly2.png').convert_alpha()
            self.frames = [fly_frame1,fly_frame2]
            y_pos = 210
        else: 
            snail_frame1 = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/snail/snail1.png').convert_alpha()
            snail_frame2 = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/snail/snail2.png').convert_alpha()
            self.frames = [snail_frame1,snail_frame2]
            y_pos = 300

        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        self.rect = self.image.get_rect(midbottom = (randint(900,1100), y_pos))


    def anim_state(self):
        self.animation_index += 0.1
        if (self.animation_index >= len(self.frames)):
            self.animation_index = 0

        self.image = self.frames[int(self.animation_index)]


    def update(self):
        self.anim_state()



        
def display_score():
    time = (pygame.time.get_ticks() - start_time)/1000
    score_surf = test_font.render(f'Score: {int(time)}',False,'Blue')
    score_rect = score_surf.get_rect(center = (400,50))
    screen.blit(score_surf,score_rect)


def obstacle_movement(obstacle_list):
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 5
            if (obstacle_rect.bottom == 300):
                screen.blit(snail_surf,obstacle_rect)
            else:
                screen.blit(fly_surf,obstacle_rect)  
                                 
          
        obstacle_list = [obstacle for obstacle in obstacle_list if obstacle.x > -100]
        return obstacle_list
    else: 
        return []


def collision(player, obstacle):
    if obstacle:
        for obstacle_rect in obstacle:
            if player.colliderect(obstacle_rect):
                return False
    return True



def player_anim():
    #play walking if on floor
    #display jump surface when player is not on floor 
    global player_surf,player_index

    if player_rect.bottom < 300:
        player_surf = player_jump
    else:
        player_index += 0.1
        if player_index >= len(player_walk):
            player_index = 0
        player_surf = player_walk[int(player_index)]



test_font = pygame.font.Font('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/font/Pixeltype.ttf', 100)


#Groups
player = pygame.sprite.GroupSingle()
player.add(Player())


obstacle_group = pygame.sprite.Group()

#Background
sky_surface = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/Sky.png').convert_alpha()
ground_surface = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/ground.png').convert_alpha()

#Player
player_walk1 = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/Player/player_walk_1.png').convert_alpha()
player_walk2 = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/Player/player_walk_2.png').convert_alpha()
player_walk = [player_walk1,player_walk2]
player_index = 0
player_jump = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/Player/jump.png').convert_alpha()
player_gravity = 0

player_surf = player_walk[player_index]
player_rect = player_surf.get_rect(midbottom = (40,300))

#Snail
snail_frame1 = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/snail/snail1.png').convert_alpha()
snail_frame2 = pygame.image.load('/home/tameron/schoolFolder/pygame_2d/UltimatePygameIntro/graphics/snail/snail2.png').convert_alpha()

snail_frame = [snail_frame1,snail_frame2]
snail_frame_index = 0
snail_surf = snail_frame[snail_frame_index]


fly_frame1 = pygame.image.load('pygame_2d/UltimatePygameIntro/graphics/Fly/Fly1.png').convert_alpha()
fly_frame2 = pygame.image.load('pygame_2d/UltimatePygameIntro/graphics/Fly/Fly2.png').convert_alpha()
fly_frame = [fly_frame1,fly_frame2]
fly_frame_index = 0
fly_surf = fly_frame[fly_frame_index]


obstacle_rect_list = []

game_run = True
start_time = 0
not_printed = True
end_time = 0
my_time = 0
game_start = True


#Timer
obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer,900)


snail_anim_timer = pygame.USEREVENT + 2
pygame.time.set_timer(snail_anim_timer,500)

fly_anim_timer = pygame.USEREVENT + 3
pygame.time.set_timer(fly_anim_timer,500)


#Game loop
while True:
    for event in pygame.event.get():
        if (event.type == pygame.QUIT):
            game_run = False
            pygame.quit()
            exit()


        if game_start:
            game_run = False
            if(event.type == pygame.KEYDOWN):
                if event.key == pygame.K_SPACE:
                    print("Hey")
                    game_run = True
                    game_start = False
            

        
#If the game is active this runs
        elif game_run:
            if(event.type == pygame.KEYDOWN):
                if (event.key == pygame.K_SPACE and player_rect.bottom >= 300):
                         player_gravity = -5

#When the player collides the game becomes inactive(false) thus this runs where it shows a game over screen
        else:
            if (event.type == pygame.KEYDOWN):
                if (event.key == pygame.K_r):
                    player_rect.x = 40
                    player_rect.midbottom = (80,300)
                    player_gravity = 0
                    obstacle_rect_list = []
                    game_run = True
                    start_time = pygame.time.get_ticks()

        if game_run:
            if (event.type == obstacle_timer):
                obstacle_group.add(Obstacle('Fly'))
                if randint(0,2):
                    obstacle_rect_list.append(snail_surf.get_rect(midbottom=(randint(900,1300),300)))
                else:
                    obstacle_rect_list.append(fly_surf.get_rect(midbottom = (randint(900,1300), 210)))
            if (event.type == snail_anim_timer):
                if (snail_frame_index == 0):
                    snail_frame_index = 1
                else:
                    snail_frame_index = 0
                snail_surf = snail_frame[snail_frame_index]
            if (event.type == fly_anim_timer):
                if (fly_frame_index == 0):
                    fly_frame_index = 1
                else: 
                    fly_frame_index = 0
                fly_surf = fly_frame[fly_frame_index]
            



    if game_start:
        in_surf = test_font.render('Space to Start',False,'Red')
        in_rect = in_surf.get_rect(center = (400,50))
        screen.blit(in_surf,in_rect)

#This is the main part of game where player snail and background are drawn
    elif game_run:
        screen.blit(sky_surface,(0,0))
        screen.blit(ground_surface, (0,300))
        display_score()         







        # Player
        player_gravity += .2
        player_anim()
        screen.blit(player_surf,player_rect)
        player_rect.y += player_gravity
        player.draw(screen)
        player.update()


        obstacle_rect_list = obstacle_movement(obstacle_rect_list)
        #Collision
        game_run = collision(player_rect,obstacle_rect_list)  


#When player collides with snail
 #       if (snail_rect.colliderect(player_rect)):
 #           game_run = False
 #           my_time = pygame.time.get_ticks() - start_time

        #Creates Collision beatween player n floor
        if (player_rect.bottom >= 300):
            player_rect.bottom = 300 
            screen.blit(player_surf,player_rect)

#This runs when player collides with snail
    else:
        screen.fill('Orange')

#Displays The score based on time
        time_surf = test_font.render(f'{int(my_time/1000)}', False, 'Red').convert_alpha()
        time_rect = time_surf.get_rect(center = (400,50))
        screen.blit(time_surf,time_rect)
        player_large = pygame.transform.rotozoom(player_surf,0,2).convert_alpha()
        player_large_rect = player_large.get_rect(center = (400, 200))
        screen.blit(player_large,player_large_rect)
#        print(my_time/1000)

#Displays The Game title on game over page
        title_surf = test_font.render('Doom Slayer', False, 'Red').convert_alpha()
        title_rect = title_surf.get_rect(center = (400,340))
        screen.blit(title_surf,title_rect)

#Tells what to press to restart game
        restart_surf = test_font.render('Press R To Restart',False,'Red').convert_alpha()
        restart_surf = pygame.transform.scale(restart_surf,(200,30))
        restart_rect = restart_surf.get_rect(center = (400,380))
        screen.blit(restart_surf,restart_rect)



    

    pygame.display.update()
    clock.tick(60)






#Obstacle Movement


