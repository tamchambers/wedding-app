# WeddingApp: a Python-based GUI App 

This is a simple, cute little Python-based GUI app that I created to ask my potential bridemaids a very important question :) 
The app was written using mainly *customtkinter* because is it beginner-friendly while adding some additional capabilities to Python's builtin *tkinter* package. 

## My Motivation (in case you're interested)
I'm not an app developer; I'm a hobbyist at best, but I've grown increasingly interested in this side of the internet. I was inspired to make an app using tkinter after completing Clear Code's free youtube course ["The ultimate introduction to modern GUIs in Python \[with tkinter\]"](https://www.youtube.com/watch?v=mop6g-c5HEY). Please go check them out and support the great content they put out!

As my first project on Github and my first GUI app, this was a fun learning experience!

# Features
1. **Validated Name Entry**: Name entry field that only accepts valid potential bridemaids names. The accepted names can be modified in data/bridemaids.json file. 
2. **Animated Text**: Text specific each person appears character-by-character after submitting a valid name. The text can be modified in data/bridemaids.json.
3. **Animated Images**: Looping animated images controlled by a custom `GifAnimator` class.
4. **Sample Images**: Sample images for four bridemaids and one bride are provided. The bridesmaids images can be modified or replaced in the assets/bridemaids/ folder, and the bride image can be modified or replaced in the assets/ folder.
5. **Confetti "Animation"**: Confetti falls from top of window when the *Yes* button is selected and was controlled by a custom `start_confetti` class.
# Screenshots
Opening window with the validated name entry field<br>
<img src="assets/opening-window.png" alt="Screenshot" width="40%"/>

Main window after submiting a valid name with an important question<br>
<img src="assets/main-window.png" alt="Screenshot" width="40%"/>
- The label "You" will appear next to the image corresponding to the name entered
- Images for each person can by swapped out in the assets/bridesmaids/ folder. The bridesmaids filenames should match the names listed in the data/bridemaids.json file.

# Installation
Download the zip file or clone the github repo

1. **Clone the repository**

2. **Create a virtual environment (recommended)**
<br>Open your terminal or command prompt and navigate to the directory where you stored the extracted WeddingApp folder.

    ```bash
    cd WeddingApp
    ```

    <br>Set up the virtual environment
    
    ```bash
    python -m venv .venv
    ```

    <br>Activate the virtual environment
    ```bash
    source .venv\Scripts\activate   # Windows
    source .venv\bin\activate       # macOS/Linux
    ```
3. **Install dependencies**

    ```bash 
    pip install -r requirements.txt
    ```

## Run the app
```bash
python main.py
```

## Notes
The code should work with python version >= 3.9. However, this was loosely tested. Below are the tested versions.
    
| OS | Python Version | Packages |
|----|----------------|----------|
| macOS | python 3.12 | customtkinter==5.2.2 |
|       |             | darkdetect==0.8.0 |
|       |             | packaging==25.0 |
|       |             | pillow==11.3.0 |
| Windows 11 | python 3.9 | customtkinter==5.2.2 |
|       |             | darkdetect==0.8.0 |
|       |             | packaging==25.0 |
|       |             | pillow==11.3.0 |


### Packaging the app
I compiled the python code for **WeddingApp** using an open-source package called *pyinstaller* and shared the executable file with my friends.<br>

**Known issues with this method**
- Packaged executables being flagged as a virus when sharing via cloud services.
- If able to download, antivirus may still flag since it is not a signed application.

**Possible solutions**
- Share source code and walk through setup.
- Leverage free online hosting services (haven't done much research myself but I've heard great things).

> NOTE:
> Regardless of technical difficulties when distributing the app, I did enjoy the learning process from using *pyinstaller*.

# Contributing
This is a personal project that I am keeping as-is, but thanks for your interest!
