# WeddingApp: a Python-based GUI App 

This is a simple, cute little GUI app that I created to ask my potential bridemaids a very important question :)
The GUI app is written using mainly *customtkinter* because is it beginner-friendly while adding some additional capabilities to Python's builtin *tkinter* package.

## My Motivation (in case you're interested)
I'm not a software engineer by any means, but I've grown increasingly interested in this side of the internet. I was inspired to make an app using tkinter after completing Clear Code's free youtube course ["The ultimate introduction to modern GUIs in Python \[with tkinter\]"](https://www.youtube.com/watch?v=mop6g-c5HEY). Please go check them out and support the great content they put out!

## Features
1. Name entry field that only accepts valid potential bridemaids names. 
2. Kind words specific to each person displayed using a typing animator.
3. Gif animator if you want to display gifs instead of still images.
4. Some cute sample images for four bridemaids and one bride.
5. A helper function to auto-wrap *customtkinter* labels.
6. An unellegant function for displaying confetti.

## How I packaged the app
I compiled the python code for **WeddingApp** using an open-source package called *pyinstaller* and shared the executable file with my friends. 

> [!NOTE]
> I had some problems with *pyinstaller* packaged executables being flagged as a virus when sharing via cloud services. However, I did enjoy the learning process from using *pyinstaller*.

## Installation
There are a few options for running the app on your system:
1. Download the zip file for the github project 
2. Clone the repository and run the python code

    The code should work with python version >= 3.9. However, this was loosely tested, so I have provided the versions for python and packages based on the operating system that I used when packaging the app.
    
    **Requirements**
    | OS | Python Version | Packages |
    |----|----------------|----------|
    | macOS | python 3.12 | customtkinter==5.2.2 |
    |       |             | darkdetect==0.8.0 |
    |       |             | packaging==25.0 |
    |       |             | pillow==11.3.0 |
    |-------|-------------|----------------|
    | windows 11 | python 3.9 | customtkinter==5.2.2 |
    |       |             | darkdetect==0.8.0 |
    |       |             | packaging==25.0 |
    |       |             | pillow==11.3.0 |

