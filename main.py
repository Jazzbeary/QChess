import tkinter as tk


board = tk.Tk()

board.geometry("640x640")
board.title("Board1")

label = tk.Label(board, text="Board", font=("arial", 18))
label.pack()

buttonframe = tk.Frame(board)
buttonframe.columnconfigure(0, weight=1)
buttonframe.columnconfigure(1, weight=1)
buttonframe.columnconfigure(2, weight=1)
buttonframe.columnconfigure(3, weight=1)
buttonframe.columnconfigure(4, weight=1)
buttonframe.columnconfigure(5, weight=1)
buttonframe.columnconfigure(6, weight=1)
buttonframe.columnconfigure(7, weight=1)

btn1 = tk.Button(buttonframe, text="R",font=("arial", 12))
btn1.grid(row=0, column=0, sticky=tk.W+tk.E)

btn2 = tk.Button(buttonframe, text="N",font=("arial", 12))
btn2.grid(row=0, column=1, sticky=tk.W+tk.E)

btn3 = tk.Button(buttonframe, text="B",font=("arial", 12))
btn3.grid(row=0, column=2, sticky=tk.W+tk.E)

btn4 = tk.Button(buttonframe, text="Q",font=("arial", 12))
btn4.grid(row=0, column=3, sticky=tk.W+tk.E)

btn5 = tk.Button(buttonframe, text="K",font=("arial", 12))
btn5.grid(row=0, column=4, sticky=tk.W+tk.E)

btn6 = tk.Button(buttonframe, text="B",font=("arial", 12))
btn6.grid(row=0, column=5, sticky=tk.W+tk.E)

btn7 = tk.Button(buttonframe, text="N",font=("arial", 12))
btn7.grid(row=0, column=6, sticky=tk.W+tk.E)

btn8 = tk.Button(buttonframe, text="R",font=("arial", 12))
btn8.grid(row=0, column=7, sticky=tk.W+tk.E)

buttonframe.pack(fill="x")

board.mainloop()
