print('''
              .o######0o.
             0###########0.      .
            o####" "######0.    (## m#o
            ####(    ######0  ._ ##.##"nn
            0####o   ###" ## (##o.######"
    o00o.    0#####o,##. ,#"  "#######(
  .0#####0.   0###########0     ########
 .0#######0.   "0#########"  _.o###'"00"
.0###########o._ ""################       _  .
0####" "#########################0      .0#0n0
#####.   ""#####################"    _  0#####
0#####.     "###################._.o##o.#####"
"0#####..##mn ""#############################
  "0#######""_    ""##################"#####"
     ""####m###m      ""############"   ####
    .########"""         .########"     "##"
    ####"##"###o        (0######"        ""
    "##".###,##     .o#o ""####.
         "##"      .0############.
                 .n##RADIUS#######

''')
print("Welcome to your doom.")
print("Your mission is to save yo ass.")
direction = input("You are currently being chased by me  ⊂(◉‿◉)つ and can either go left or right. "
                  "Choose your destiny : "). lower()
if direction == 'left':
    print("Okay that was luck.But now you are faced with the great ocean.")
    move = input(" Do you wait for a boat or swim? "). lower()
    if move == 'wait':
        print("Sheh. Still alive. Alright soldier, last test. "
              "You waited for the boat, crossed the ocean and reached a ship 3 doors:"
              "Red, Yellow and Blue. Choose the right one, you live. Choose the wrong one "
              "and I can finally end you ^^ ")
        door = input("Make your choice: "). lower()
        if door == 'blue':
            print('''uhh my bad. I forgot thats where i store my cat when its mad at me. 
            It kinda skins you alive when its that angry-
                         ._
                      .-'  `-.
                   .-'        \
                  ;    .-'\\    ;
                  `._.'    ;   |
                           |   |
                           ;   :
                          ;   :
                          ;   :
                         /   /
                        ;   :                   ,
                        ;   |               .-"7|
                      .-'"  :            .-' .' :
                   .-'       \\         .'  .'   `.
                 .'           `-. ""-.-'`""    `",`-._..--"7
                 ;    .          `-.J `-,    ;"`.;|,_,    ;
               _.'    |         `"" `. ."""--. o \\:.-. _.'
            .""       :            ,--`;   ,  `--/}o,' ;
            ;   .___.'        /     ,--.`-. `-..7_.-  /_
             \\   :   `..__.._;    .'__;    `---..__.-'-.`"-,
             .'   `--. |   \\_;    \'   `-._.-")     \\  `-,
             `.   -.`_):      `.   `-"""`.   ;__.' ;/ ;   "
               `-.__7"  `-..._.'`7     -._;'  ``"-''
                                 `--.,__.'              fsc
            ''')
        elif door == 'red':
            print('''Woops. Rooms on fire. hahahaha-
                        (  .      )
                    )           (              )
                            .  '   .   '  .  '  .
                    (    , )       (.   )  (   ',    )
                    .' ) ( . )    ,  ( ,     )   ( .
                ). , ( .   (  ) ( , ')  .' (  ,    )
                (_,) . ), ) _) _,')  (, ) '. )  ,. (' )
            jgs^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

            ''')
        elif door == 'yellow':
            print("Nooooo. You lived. (╥﹏╥)")
        else:
            print("Bleh. Dead. Loser.")
    else:
        print(r'''Patience was the key darling. My pet was too hungry to resist you
                 .-._   _ _ _ _ _ _ _ _
        .-''-.__.-'00  '-' ' ' ' ' ' ' ' '-.
        '.___ '    .   .--_'-' '-' '-' _'-' '._
         V: V 'vv-'   '_   '.       .'  _..' '.'.
           '=.____.=_.--'   :_.__.__:_   '.   : :
                   (((____.-'        '-.  /   : :
         snd                         (((-'\ .' /
                                   _____..'  .'
                                  '-._____.-'
         ''')
else:
    print('''womp womp i ate you. Kinda salty 
          ,--.     ,--.
         (  O )   (  O )
          `--'  \\  `--'
                 \\   _
           >-.   /   /| 
              `-.__.'
    ''')
