define config.default_music_volume = 0.1

define jose = Character("Jose",)
define jose0 = Character("Jose")
define historian = Character("The Historian")
define doreen = Character("Doreen")
define narrator = Character("Narrator")

define centered = Character("Centered")


# The game starts here.
label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg interview
    play music "audio/idle.mp3"
    jump chapter6
    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.
    show narrator akio at center:
        zoom 0.5

    narrator "July 29, 1982, New York City"
    narrator "Jose Garcia Villa, a National Artist of the Philippines, 
    receiver of a Guggenheim Fellowship, a Philippines Heritage Award, 
    a Rockefeller Foundation Fellowship, and many more awards. By all accounts, 
    a  highly acclaimed writer."
    narrator "And now you, Doreen Fernandez, have the opportunity to interview him."
    hide narrator 

    show doreen normal at center:
        zoom 1.8
    doreen "Thank you, I'm very pleased and thankful for this opportunity to 
    interview you, one of the great short story and poem writers of your generation."
    doreen "Now, to start our interview, I've been pondering a while about my first question."
    hide doreen

label choices:
    show doreen normal at center:
        zoom 1.8
    doreen "I would like to ask,"
menu:
    "Which of your contemporaries did you consider a good poet?":
        jump choices_1a
    "Which of your short stories did you like most?":
        jump choices_1b
    "Which poets do you consider to be the best?":
        jump choices_1c
    "(end interview)":
        jump choices_1common

label choices_1a:
    hide doreen
    show jose normal at center:
        zoom 1.8
    jose "Which of my contemporaries was a good poet? Well, certainly no one among 
    the Filipinos. I can commend Nick Joaquin; though he isn't exactly my contemporary."
    hide jose
    show doreen normal at center:
        zoom 1.8
    doreen "That's quite interesting, but didn't you say Joaquin was too \"pinned down\" to the 
    Philippines?"
    hide doreen
    show jose normal at center:
        zoom 1.8
    jose "I was speaking of his short stories. His poems are more universal. They touch the essence of life
    Joaquin is the best of them. The others just spewed amateur work with no background. Certainly, your poems
    show your background in reading poetry."
    hide jose
    show doreen normal at center:
        zoom 1.8
    doreen "I see, but weren't you too harsh on the other Filipino poets? What about Tita Lacambra Ayala, Eric Torres, or Virgie Moreno?"
    hide doreen
    show jose normal at center:
        zoom 1.8
    jose "I'm someone who is very objective. Ayala has no background and craft and is writing badly today. Torres is dreadful, I've met him
    and his work is awful." 
    jose "As for Moreno, she is very gifted and her \"Batik-makers\" is full of control. There's a reason I included her in
    Bravo, my poem collection." 
    jose "Now, do you have any more questions?"
    hide jose
    jump choices

label choices_1b:
    hide doreen
    show jose normal at center:
        zoom 1.8
    jose "Well, my first published works were short stories, but all of them were trash. One of my works that I like the most is \"Footnote to the Youth,\"
    but that was years later."
    hide jose
    show doreen normal at center:
        zoom 1.8
    doreen "I remember one of your early short stories won a sizeable award. Do you consider \"Mir-i-nisa\" trash?"
    hide doreen
    show jose normal at center:
        zoom 1.8
    jose "Mir-i-nisa? That story was absolute trash. I just wrote it to win the P1000 prize. I'm sorry to Fernando Leaño; he wrote the better story.
    He definitely should have won."
    jose "The critics and judges were mindless, that's why they picked the trash I wrote over Leaño's \"Behind the Mirror.\"
    I just needed the money so that I could pay the fare to the US"
    jose "Now, do you have any more questions?"
    hide jose
    jump choices

label choices_1c:
    show jose normal at center:
        zoom 1.8
    hide doreen
    jose "Well, some of my favorites are E. E. Cummings, Gerald Hopkins, Emily Dickinson, Eleanor Wylie.... Oh! There's also Gloria Potter, she's the best I've taught."
    hide jose
    show doreen normal at center:
        zoom 1.8
    doreen "What about among the Filipinos?"
    hide doreen
    show jose normal at center:
        zoom 1.8
    jose "Well, Nick Joaquin and Leaño are good, but most of my favorites are American"
    jose "Now, do you have any more questions?"
    hide jose
    jump choices

label choices_1common:
    show doreen normal at center:
        zoom 1.8
    doreen "Well, I think that concludes our interview, thank you for giving me your time and effort."
    hide doreen
    show jose normal at center:
        zoom 1.8
    jose "It was my pleasure"
    hide jose

    show historian inquisitive at center:
        zoom 1.8
    historian "This is my historian's note, blah blah insights and a recap of the most important things"
    historian "But how did Villa turn out like this? Let's see if his childhood had anything to do with it."
    hide historian

    show narrator idle at center:
        zoom 1.7
    narrator "Chapter 2"
    hide narrator

label title:
    scene bg title
    centered "Chapter 2"
    jose "hi"
    pause
    jump chapter2

label chapter2:
    jose "hello"
    jump chapter6
    return

label chapter6:

#PLACEHOLDER BG
    scene bg interview

    show narrator akio at center:
        zoom 0.5

    narrator "One fateful day in 1929, Jose Garcia Villa had the idea to write a series of..." 
    narrator "Let's say,"
    narrator "risque poems."
    hide narrator
    
    show jose writing_distressed at center:
        zoom 0.5
    play sound "audio/voiceline.mp3"
    jose "Ugh, no matter what I do I can't seem to think of what I'll write about in my new poems"
    hide jose
    show jose writing at center:
        zoom 0.5
    jose "Wait"
    hide jose
    show jose discovery at center:
        zoom 0.5
    jose "I remember now"
    hide jose
    show jose writing at center:
        zoom 0.5
    jose "Whitman's \"Leaves of Grass\" was truly exceptional"