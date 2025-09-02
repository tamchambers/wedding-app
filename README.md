# Documentation

# Tasks 
## Setup 
### Basics
- [x] initial layout structure
#### Intro Section
- [ ] put together some text for each person (something nice to say)
#### Information Section
- [ ] update the area with the information about the wedding
	- [x] add a lighter frame color to the information section
	- [x] move bridesmaid fig to the frame
	- [ ] add bridemaid dress options with examples from the websites 
		- [ ] BABARONI - Dusty Sage - Chiffon
		- [ ] Kennedy Blue - Sage - Chiffon

### Features
- [x] add tam waving still
- [x] add question
- [x] add buttons for answers
- [x] add bridesmaid still image
- [x] setup button callback functions

## New Features
- [x] add confetti when someone answers for when one button is pressed
- [x] use sample animation to implement feature
- [ ] add animation for tam waving (maybe) 
- [x] add floating text to say some phrases
    - [x] hello, <name>
    - [x] ...
- [ ] twinkling background animation
- [x] change current "questions frame" to 
    - [x] remove actual question
    - [x] add bridesmaid gif here
    - [x] create opening frame for more information 
        - [x] before: bridesmaid animation 
        - [x] after: more detailed information from [`info section`](#Information-Section) 

## Code Restructure
- [ ] TODO: implement way to input bridesmaid's name & then pull out the correct info
	- [ ] store data in a JSON file
	- [ ] read in data from JSON file
	- [x] add text entry
- [x] TODO: move current canvas to be the next scene after the name is input
	- [x] NEW FIRST PAGE: Hi from Tam! I have a surprise for you. Please enter your name...
- [x] rework code base to be simple and structured
    - [x] move classes and functions into utilities dir
    - [x] convert and move widgets into class 

#### Digital Art
- [ ] confetti animation
- [ ] tam waving animation 
- [ ] each bridesmaids animations 

#### Extra
- [ ] update confetti to be an actual overlay
