"""Animação de máquina de escrever no terminal com cores ANSI."""

import enum
import sys
import time


class Velocity(enum.Enum):
    NORMAL = 0
    SLOW = 0.45
    MEDIUM = 0.30
    FAST = 0.15
    ULTRAFAST = 0.10


COLORS = ["\033[34m", "\033[31m", "\033[32m", "\033[33m"]  # Azul, Vermelho, Verde, Amarelo
RESET = "\033[0m"


def typewriter(text: str, velocity: Velocity = Velocity.FAST):
    """Exibe texto letra por letra com alternância de cores."""
    color_index = 0
    for char in text:
        sys.stdout.write(COLORS[color_index] + char + RESET)
        sys.stdout.flush()
        time.sleep(velocity.value)
        color_index = (color_index + 1) % len(COLORS)
    sys.stdout.write("\n")


def main():
    texto = (
        "Animação de máquina de escrever, como o nome sugere, é um efeito que se parece com\n"
        "uma animação de digitação, como sendo digitado por uma máquina de escrever.\n"
        "Vamos criar essa animação sem JavaScript, HTML ou CSS.\n"
        "Apenas usando o PYTHON!"
    )
    typewriter(texto, Velocity.ULTRAFAST)


if __name__ == "__main__":
    main()
