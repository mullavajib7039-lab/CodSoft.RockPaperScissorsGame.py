import tkinter as tk
import random

window=tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("400x400")
window.configure(bg="#ffc0cb")
button_style={
    "width":12,
    "height":2,
    "bg":"#1E09BE",
    "fg":"white",
    "activebackground":"#da2020",
    "bd":10
}
heading_label=tk.Label(window,text=" ROCK, PAPER ,SCISSORS",font=("Arial",16))
heading_label.pack(pady=20)
button_frame=tk.Frame(window)
button_frame.pack(pady=10)
Rock_Button=tk.Button(window,text="Rock",command=lambda: play("Rock"),**button_style)
Rock_Button.pack(padx=15,pady=10)
Paper_Button=tk.Button(window,text="Paper",command=lambda:play("Paper"),**button_style)
Paper_Button.pack(padx=15,pady=10)
Scissors_Button=tk.Button(window,text="Scissors",command=lambda:play("Scissors"),**button_style)
Scissors_Button.pack(padx=15,pady=10)
result_label= tk.Label(window,text="",font=("Arial",12))
result_label.pack(pady=50)

def play(user):
    option=["Rock","Paper","Scissors"]
    com_choice=random.choice(option)
    if user==com_choice:
        result="It's a Draw!"
    elif (user == "Rock" and com_choice == "Scissors")or\
         (user == "Paper" and com_choice == "Rock")or\
         (user == "Scissors" and com_choice == "Paper"):
        result = "You Lose!"
    else:
        result = "You Win!"
        result_text=f"You Chose {user} Computer chose {com_choice} Result:{result}"
        result_label.config(text=result_text)
 
        
window.mainloop()
