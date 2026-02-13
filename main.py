import tkinter as tk
root = tk.Tk()
# def main():
    
#     root.title("Quiz Game")
#     root.geometry("600x400")
#     label = tk.Label(root, text="Welcome to the Quiz!", font=("Arial", 16))
#     label.pack(pady=20) 
#     close_button = tk.Button(root, text="Close", command=root.destroy)
#     close_button.pack(pady=10)
#     root.mainloop()


    

    

def quizme(q,a):
    score = 0
    root.title("Quiz Game")
    root.geometry("600x400")
    label = tk.Label(root, text="Welcome to the Quiz!", font=("Arial", 16))
    label.pack(pady=20) 
    close_button = tk.Button(root, text="Close", command=root.destroy)
    close_button.pack(pady=10)
    
    for i in range(len(q)):
        print(q[i])
        text_widget = tk.Label(root, text=q[i])
        text_widget.pack(pady=10)
        
        entry = tk.Entry(root, width=30, font=("Arial", 12))
        entry.pack(pady=5)
        # useranswer = input("Your response: ")
        useranswer = entry.get().strip()
        submit_btn = tk.Button(root, text="Submit", command=submit)
        submit_btn.pack(pady=10)
    
        if useranswer.lower() == a[i].lower():
            print("Correct!")
            score +=1
        else:
            print("Wrong. Answer: "+a[i])
        root.mainloop()
    return(score)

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

finalscore = quizme(questions,answers)

print("You got "+str(finalscore)+"/"+str(len(questions)))