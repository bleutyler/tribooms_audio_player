
import winsound
import random
import time


if __name__ == "__main__":

    for number in range(1,8):
        time.sleep(random.randint(1,8))
        winsound.Beep(1000, 500)
        winsound.PlaySound(f"audio_files/fart{number}.Wav", winsound.SND_FILENAME)