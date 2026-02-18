import tkinter as tk
from functools import partial
root = tk.Tk()
# def main():
    
#     root.title("Quiz Game")
#     root.geometry("600x400")
#     label = tk.Label(root, text="Welcome to the Quiz!", font=("Arial", 16))
#     label.pack(pady=20) 
#     close_button = tk.Button(root, text="Close", command=root.destroy)
#     close_button.pack(pady=10)
#     root.mainloop()

questions = [
    "What is the world's fastest land mammal?",
    "Who is the main character of Sesame Street?",
    "What is the capitol of Maine?",
    "What is the smallest planet in our solar system?",
    "Is a tomato a fruit or vegetable? "
]

answers = [
    "Cheetah",
    "Elmo",
    "Augusta",
    "Mercury",
    "Fruit"
]
def get_input(box):
    # Get single-line input
    global i,score
    
    entry_text = box.get().strip()

    answers[i]
    if entry_text == answers[i]:
         score+=1
         answerstatus.config(text= "Correct")
    else:
         answerstatus.config(text= "Incorrect")

    
    i+=1
    if i == 5:
         answerstatus.config(text= "Game Over. Your Score:"+str(score))
    else:
        text_widget.config(text=questions[i])
    # Display the inputs
    
    return
score = 0
root.title("Quiz Game")
root.geometry("600x400")
label = tk.Label(root, text="Welcome to the Quiz!", font=("Arial", 16))
label.pack(pady=20) 
answerstatus= tk.Label(root, text= "", font=("Arial", 16))
answerstatus.pack(pady=25) 
close_button = tk.Button(root, text="Close", command=root.destroy)
close_button.pack(pady=10)
i = 0
    

text_widget = tk.Label(root, text=questions[i])
text_widget.pack(pady=10)
        
entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=5)
        # useranswer = input("Your response: ")
        
submit_btn = tk.Button(root, text="Submit", command=lambda: get_input(entry))
submit_btn.pack(pady=10)
        # useranswer = str(get_input(entry))
        # if useranswer.lower() == a[i].lower():
        #     print("Correct!")
        #     score +=1
        # else:
        #     print("Wrong. Answer: "+a[i])
        # root.mainloop()

# def quizme(q,a):
    # score = 0
    # root.title("Quiz Game")
    # root.geometry("600x400")
    # label = tk.Label(root, text="Welcome to the Quiz!", font=("Arial", 16))
    # label.pack(pady=20) 
    # close_button = tk.Button(root, text="Close", command=root.destroy)
    # close_button.pack(pady=10)
    
    # for i in range(len(q)):
    #     print(q[i])
    #     text_widget = tk.Label(root, text=q[i])
    #     text_widget.pack(pady=10)
        
    #     entry = tk.Entry(root, width=30, font=("Arial", 12))
    #     entry.pack(pady=5)
    #     # useranswer = input("Your response: ")
        
    #     submit_btn = tk.Button(root, text="Submit", command=lambda: get_input(entry))
    #     submit_btn.pack(pady=10)
    #     useranswer = str(get_input(entry))
    #     if useranswer.lower() == a[i].lower():
    #         print("Correct!")
    #         score +=1
    #     else:
    #         print("Wrong. Answer: "+a[i])
    #     root.mainloop()
    # return(score)



# finalscore = quizme(questions,answers)

# print("You got "+str(finalscore)+"/"+str(len(questions)))
root.mainloop()