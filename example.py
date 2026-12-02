import pygame
from pygame import mixer


pygame.init()
mixer.init()

screen = pygame.display.set_mode((1000, 750))
height = screen.get_height()
width = screen.get_width()
timer = pygame.time.Clock()

pygame.display.set_caption("Free Spotify")
icon = pygame.image.load("ishowspeed.jpg")
pygame.display.set_icon(icon)

WHITE = (255, 255, 255)
color_dark = (100, 100, 100)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

color = "grey"
screen.fill(color)

nomusic = pygame.transform.smoothscale(
    pygame.image.load("no music loaded icon.jpg").convert_alpha(), (250, 250)
)
screen.blit(nomusic, nomusic.get_rect(center=(500, 275)))

font1 = pygame.font.SysFont("arial", 20)
text1 = font1.render("No Song Playing", True, (0, 0, 0))
text_rect = text1.get_rect(center=(500, 425))
screen.blit(text1, text_rect)

back_icon = pygame.transform.smoothscale(
    pygame.image.load("backwards.png").convert_alpha(), (35, 35)
)
play_icon = pygame.transform.smoothscale(
    pygame.image.load("play.jpg").convert_alpha(), (50, 50)
)
forward_icon = pygame.transform.smoothscale(
    pygame.image.load("fowards.png").convert_alpha(), (35, 35)
)

# Song, cover, and title data
songs = [
    {
        "file": "perfect.mp3",
        "cover": pygame.transform.smoothscale(
            pygame.image.load("perfectcover.jpg").convert_alpha(), (250, 250)
        ),
        "title": "Perfect by Ed Sheeran",
    },
    {
        "file": "treat.mp3",
        "cover": pygame.transform.smoothscale(
            pygame.image.load("treatcover.jpg").convert_alpha(), (250, 250)
        ),
        "title": "Treat You Better",
    },
]

song_index = 0
pygame.mixer.music.load(songs[song_index]["file"])

def show_song():
    screen.fill(color)

    cover = songs[song_index]["cover"]
    screen.blit(cover, cover.get_rect(center=(500, 275)))

    title = font1.render(songs[song_index]["title"], True, (0, 0, 0))
    screen.blit(title, title.get_rect(center=(500, 425)))


pygame.display.flip()

paused = False
playing = False
running = True

while running:
    back = pygame.Rect(375, 475, 50, 50)
    play = pygame.Rect(465, 465, 70, 70)
    forward = pygame.Rect(575, 475, 50, 50)

    mouse = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Play/pause
            if play.collidepoint(mouse):
                if not playing:
                    pygame.mixer.music.load(songs[song_index]["file"])
                    pygame.mixer.music.play()
                    show_song()
                    playing = True
                    paused = False

                elif paused:
                    pygame.mixer.music.unpause()
                    paused = False

                else:
                    pygame.mixer.music.pause()
                    paused = True

            # Previous song
            elif back.collidepoint(mouse):
                song_index = (song_index - 1) % len(songs)
                pygame.mixer.music.load(songs[song_index]["file"])
                pygame.mixer.music.play()
                show_song()
                playing = True
                paused = False

            # Next song
            elif forward.collidepoint(mouse):
                song_index = (song_index + 1) % len(songs)
                pygame.mixer.music.load(songs[song_index]["file"])
                pygame.mixer.music.play()
                show_song()
                playing = True
                paused = False

    # Base background
    if not playing:
        screen.fill(color)
        screen.blit(nomusic, nomusic.get_rect(center=(500, 275)))
        screen.blit(text1, text_rect)
    else:
        show_song()

    # Draw controls
    pygame.draw.rect(screen, WHITE, back)
    pygame.draw.rect(screen, WHITE, play)
    pygame.draw.rect(screen, WHITE, forward)

    screen.blit(back_icon, back_icon.get_rect(center=back.center))
    screen.blit(play_icon, play_icon.get_rect(center=play.center))
    screen.blit(forward_icon, forward_icon.get_rect(center=forward.center))

    # Hover effects
    if back.collidepoint(mouse):
        pygame.draw.rect(screen, (189, 188, 188), back)
        screen.blit(back_icon, back_icon.get_rect(center=back.center))

    if play.collidepoint(mouse):
        pygame.draw.rect(screen, (189, 188, 188), play)
        screen.blit(play_icon, play_icon.get_rect(center=play.center))

    if forward.collidepoint(mouse):
        pygame.draw.rect(screen, (189, 188, 188), forward)
        screen.blit(forward_icon, forward_icon.get_rect(center=forward.center))

    pygame.display.flip()
    timer.tick(60)

pygame.quit()