import os
import sys
from playsound3 import playsound

# Fonction pour obtenir le chemin absolu des ressources, compatible avec PyInstaller
def resource_path(relative_path: str) -> str:
    base_path = getattr(
        sys,
        "_MEIPASS",
        os.path.dirname(os.path.abspath(__file__)),
    )
    return os.path.join(base_path, relative_path)


def scp450():
    playsound(resource_path("Audio/SCP-450 Screamer Sound Effect.mp3"))


def g_freddy():
    playsound(resource_path("Audio/Golden Freddy Jumpscare EARRAPE.mp3"))


def c_moi():
    playsound(resource_path("Audio/c moi meme.mp3"))


def slenderman():
    playsound(resource_path("Audio/Slender man sound effect.mp3"))


def slendytubbies():
    playsound(resource_path("Audio/Slendytubbies classic Tinky Winky scream full version EARRAPE!!!! 4.mp3"))


def metal_pipe():
    playsound(resource_path("Audio/metal pipe MAX EARRAPE.mp3"))


def Minecraft_cave():
    playsound(resource_path("Audio/Minecraft - Cave 5 - Gaming Sound Effect Minecraft (HD) Sound Effects.mp3"))


def flightreacts():
    playsound(resource_path("Audio/FlightReacts Screaming sound effect.mp3"))


def flashbang():
    playsound(resource_path("Audio/Flashbang + gah dayum.mp3"))