import time
import os

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def show_leds(leds):
    """Displays the LED pattern using emojis."""
    print(' '.join(['🔴' if led else '⚫' for led in leds]))

def led_pattern(length=8, delay=0.2, cycles=3):
    """Simulates LED movement left to right and right to left."""
    for _ in range(cycles):
        # Move left to right
        for i in range(length):
            leds = [0] * length
            leds[i] = 1
            clear_screen()
            show_leds(leds)
            time.sleep(delay)

        # Move right to left
        for i in range(length - 2, 0, -1):  # Avoid repeating ends
            leds = [0] * length
            leds[i] = 1
            clear_screen()
            show_leds(leds)
            time.sleep(delay)

# Run the LED pattern
if __name__ == "__main__":
    led_pattern()
