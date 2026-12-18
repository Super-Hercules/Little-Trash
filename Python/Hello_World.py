import string
import time
import random
import subprocess

text = "Hello World"

def main():
    temp = ""
    for char in text:
        visible = ''.join(c for c in string.printable if c.isprintable())
        order = random.sample(visible, len(visible)) 
        for i in order:
            if i == char or char == " ":
                print(temp + i, end="\r", flush=True)
                temp += char
                break
            else:
                time.sleep(0.005)
                print(temp + i, end="\r", flush=True)
    # print("\n" + temp)
    print()
    # subprocess.call("pause", shell=True)   #Windows Pause

if __name__ == "__main__":
    main()