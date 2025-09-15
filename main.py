from time import *
import random as r

def mistake(partest, usertest):
    error = 0
    for i in range(len(partest)):
        try:
            if partest[i] != usertest[i]:
                error = error + 1
        except:
            error = error + 1
    return error

def speed_time(time_s, time_e, userinput):
    time_delay = time_e - time_s
    time_R = round(time_delay, 2)
    speed = len(userinput)/time_R
    return round(speed)

if __name__ == "__main__":
    while True:
        ck = input("Ready to start test: yes/no:   ")
        if ck == "yes":
            test = ["Words per minute (WPM) is a measure of typing speed, commonly used in recruitment. For the purposes of WPM measurement a word is standardized to five characters or keystrokes. Therefore, brown counts as one word, but accounted counts as two. The benefits of a standardized measurement of input speed are that it enables comparison across language and hardware boundaries. The speed of an Afrikaans-speaking operator in Cape Town can be compared with a French-speaking operator in Paris."]
            print ("     ******** TYPING SPEED ********        ")
            print(test)
            print()
            print()
            time_1 = time()
            testinput = input("  Enter: ")
            time_2 = time()

            print("Speed: ", speed_time(time_1, time_2, testinput), " w/sec")
            print("Error: ", mistake(test, testinput))
        elif ck == "no":
            print("Thank You")
            break
        else:
            print("Wrong Input")