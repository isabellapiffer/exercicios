# Exercício 019
# Toque o arquivo de áudio audio.mp3.
# NÍVEL: Fácil

# Usando a biblioteca playsound:
from playsound import playsound
playsound('audio.mp3')

# Outra forma (usando a biblioteca pygame):
import pygame

pygame.init()
pygame.mixer.music.load('audio.mp3')
pygame.mixer.music.play()
input()
