import pygame
import cmpt120image as img

import csv
import random
import draw

###############################################################
# Keep this block at the beginning of your code. Use caution before you modify.
# If you want to hardcode to speed up development, you can do so

# For example, set just ENV = "v" if coding in VS Code.
# You'll need to uncomment before submission!
def init_env():
    print("\nWelcome! Before we start...")
    env = input("Are you using VS Code (v), Replit (r) or IDLE (i)? ").lower()
    while env not in "vri":
        print("Environment not recognized, type again.")
        env = input("Are you using VS Code (V), Replit (r) or IDLE (i)? ").lower()
    print("Great! Have fun!\n")
    return env

# Use the play_sound() function below to play sounds. 
# soundfilename does not include the .wav extension, 
# e.g. playSound(apples,ENV) plays apples.wav
def play_sound(soundfilename,env):
    if env == "v" or env == "i":
        pygame.mixer.init()
        pygame.mixer.music.load("sounds/"+soundfilename+".wav")
        pygame.mixer.music.play()
    elif env == "r":
        from replit import audio
        audio.play_file("sounds/"+soundfilename+".wav")
#ENV = initEnv()
###############################################################

#csv loading
def load_words(filename= "blackfoot.csv"):
    words=[]
    with open(filename, "r") as f:
        for line in f:
            w= line.strip()
            if w:
                words.append(w)
    return words

#learn mode
def learn_mode(words, n, ENV):
    print(f"\n---learn mode({n} words)---\n")

    subset= words[:n]
    random.shuffle(subset)

    for word in subset:
        print("showing: ", word)

        image= img.get_image ("images/" + word + ".png")
        canvas= img.get_white_image(400, 300)

        height= len(image)
        width= len(image[0])
        max_r= 300-height
        max_c= 400- width
        row= random.randint(0, max_r)
        col= random.randint(0, max_c)

        draw.draw_item(canvas, image, row, col)
        img.show_image(canvas)
        play_sound(word, ENV)
        input("press enter for next word...")

    print("\nThanks for learning\n")

#play mode
def play_mode(words, n, ENV):
    print("\n---play mode---")
    pool = words[:n]
    if len(pool)< 3:
        print("you need at least three words, please change settings")
        return
    while True:
        try:
            rounds= int(input("how many round?"))
            if rounds>0:
                break
        except:
            pass
        print("enter a positive number")

    score= 0
    for r in range(rounds):
        print(f"\n---round {r+1}---")

        #three different challenge words
        challenge= random.sample(pool, 3)
        spoken= random.choice(challenge)
        counts= {}

        #canvas
        canvas= img.get_white_image(600, 400)

        #for each challenge word
        for word in challenge:
            base= img.get_image("images/" + word + ".png")
            copies= random.randint(1,4)
            counts[word]= copies
            #random recolor color
            color=[random.randint(0, 255) for _ in range(3)]
            transformed= draw.recolor_image(base, color)   #then apply recolor

            #perchance minify
            if random.choice([True, False]):
                try:
                    transformed= draw.minify(transformed)
                except:
                    pass

            #perchance mirror
            if random.choice([True, False]):
                transformed= draw.mirror(transformed)

            #draw each copy
            ih= len(transformed)
            iw= len(transformed[0])
            for _ in range(copies):
                max_r= 400-ih
                max_c= 600-iw
                row= random.randint(0, max_r)
                col= random.randint(0, max_c)
                draw.draw_item(canvas, transformed, row, col)
        img.show_image(canvas)  #show canvas
        play_sound(spoken, ENV)   #play sound of spoken word
        #how many did user count
        guess= int(input(f"how many '{spoken}' do you see? "))
        correct= counts[spoken]
        if guess == correct:
            print("you got it right!")
            score += 1
        else:
            print( f"womp womp, you got it wrong, the correct answer was {correct}")
    print(f"\nGame Over!! your score: {score}/{rounds}\n")

#settings
def settings_menu(words, current_n):
    total= len(words)
    print("\n--- settings---")
    print(f"currently learning {current_n} words")
    print(f"allowed range: 3 to {total}")

    while True:
        try:
            new_n= int(input("enter number or type 0 to cancel:"))
            if new_n == 0:
                return current_n
            if 3 <= new_n <= total:
                return new_n
        except:
            pass
        print("oops, i didn't get that, try again")

#main menu
def main():
    ENV= init_env()
    words= load_words()
    n=3 
    while True:
        print("main menu")
        print("1. learn")
        print("2. play")
        print("3. settings")
        print("4. quit")
        choice= input("choose (1-4): ").strip()

        if choice=='1':
            learn_mode(words, n, ENV)
        elif choice== '2':
            play_mode(words, n, ENV)
        elif choice=='3':
            n= settings_menu(words, n)
        elif choice== '4':
            print("byee, see you next time")
            break
        else:
            print("sorry, I didn't get that, try again")

if __name__=="__main__":
    main()

#WOOP WOOP IT'S DONEEEEEE!!!! YESSSSSSS!!!!!