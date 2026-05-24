import pygame, array

class Audio:
    "Sound"
    @staticmethod
    def play(freq):
        pygame.mixer.init(frequency=22050, size=-16, channels=1)
        buf = array.array('h', [int(3000 * (t * freq % 1.0)) for t in [i/22050 for i in range(2205)]])
        pygame.mixer.Sound(buffer=buf).play()
