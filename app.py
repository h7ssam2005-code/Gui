from tkinter import *
import webbrowser
def open_link():
    link = url_entry.get()
    if link.strip() != "":
        webbrowser.open(link)

def search_google():
    query = search_entry.get()
    if query.strip() != "":
        webbrowser.open(f"https://www.google.com/search?q={query}")
root = Tk()
root.title("Mobile Browser")
root.geometry("350x600")  
root.geometry("350x600")
screen = Frame(root, bg="#e6e6e6", width=330, height=560, bd=0, relief="flat")
screen.place(relx=0.5, rely=0.5, anchor="center")
title_label = Label(screen, text="Mini Browser", font=("Helvetica", 16, "bold"),
                    bg="#e6e6e6", fg="#333333")
title_label.pack(pady=20)
link_frame = Frame(screen, bg="#e6e6e6")
link_frame.pack(pady=15)

url_entry = Entry(
    link_frame, 
    width=25, 
    font=("Helvetica", 14),
    relief="flat",
    bg="#ffffff",
    fg="#333333",
    highlightthickness=1,
    highlightbackground="#b5b5b5"
)
url_entry.pack(side=LEFT, padx=5, ipady=7)

go_button = Button(
    link_frame,
    text="Go",
    font=("Helvetica", 12, "bold"),
    bg="#4a4a4a",
    fg="white",
    padx=15,
    pady=5,
    relief="flat",
    activebackground="#333333",
    command=open_link
)
go_button.pack(side=LEFT, padx=5)
search_frame = Frame(screen, bg="#e6e6e6")
search_frame.pack(pady=20)
search_entry = Entry(
    search_frame, 
    width=25, 
    font=("Helvetica", 14),
    relief="flat",
    bg="#ffffff",
    fg="#333333",
    highlightthickness=1,
    highlightbackground="#b5b5b5"
)
search_entry.pack(side=LEFT, padx=5, ipady=7)
search_button = Button(
    search_frame,
    text="Search",
    font=("Helvetica", 12, "bold"),
    bg="#4a4a4a",
    fg="white",
    padx=10,
    pady=5,
    relief="flat",
    activebackground="#333333",
    command=search_google
)
search_button.pack(side=LEFT, padx=5)

exit_button = Button(
    screen,
    text="Exit",
    font=("Helvetica", 12, "bold"),
    bg="#d9534f",
    fg="white",
    padx=20,
    pady=7,
    relief="flat",
    activebackground="#c9302c",
    command=root.destroy
)
exit_button.pack(pady=40)

root.mainloop()

