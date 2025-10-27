import customtkinter as ctk
import winsound
from PIL import Image
from activity import get_active_window
dogClosed = ctk.CTkImage(
    light_image=Image.open("dogClosed.gif"),  # shown in light mode
    dark_image=Image.open("dogClosed.gif"),   # shown in dark mode 
    size=(350, 350)  # optional resize
)
dogOpen = ctk.CTkImage(
    light_image=Image.open("dogOpen.gif"),  # shown in light mode
    dark_image=Image.open("dogOpen.gif"),   # shown in dark mode
    size=(350, 350) 
)
class MyFrame(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        self.config = False
        self.watchlist = []
        super().__init__(master, **kwargs)

        # add widgets onto the frame, for example:
        self.bg_label = ctk.CTkLabel(self, image=dogClosed, text="")
        self.button = ctk.CTkButton(self, text="Settings", command = self.configureScreen)
        self.button.place(relx=0.5, rely=0.9, anchor="center")
        self.bg_label.place(relx=0.58, rely=0.45, anchor="center")
        self.changeDog()
        self.bg_label.place(relx=0.58, rely=0.45, anchor="center")
        self.configure(fg_color="#ffabc7")
        self.label = ctk.CTkLabel(self, text="")
    def changeDog(self):
        app, title = get_active_window()
        if any(word.lower() in (app + " " + title).lower() for word in self.watchlist) and not self.config:
            self.bg_label.configure(image=dogOpen)
            winsound.PlaySound("dogBark.wav", winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC)
        else:
            self.bg_label.configure(image=dogClosed)
            winsound.PlaySound(None, winsound.SND_PURGE)
        self.after(3000, self.changeDog)  # update every 3 seconds  
    def configureScreen(self):
        self.config = True
        self.bg_label.place_forget()
        self.button.place_forget()
        self.configure(fg_color="#ffabc7") 
        self.entry = ctk.CTkEntry(self, placeholder_text="What apps do you want to avoid?", width=205)
        self.entry.place(relx=0.5, rely=0.1, anchor="center")
        self.entry.bind("<Return>", self.add_app)

        self.label.configure(text="\n".join(self.watchlist))
        self.label.place(relx=0.5, rely=0.2, anchor="center")

        self.button = ctk.CTkButton(self, text="Lock In!!", command=self.return_home, fg_color="#7cabf7")
        self.button.place(relx=0.5, rely=0.9, anchor="center")

    def add_app(self, event=None):
        new_app = self.entry.get().strip()
        if new_app and new_app not in self.watchlist:
            self.watchlist.append(new_app)
            print("added:", new_app)
            self.label.configure(text="\n".join(self.watchlist))
            self.label.place(relx=0.5, rely=0.2, anchor="center")
        self.entry.delete(0, "end")
    def return_home(self):
        self.config = False
        self.entry.place_forget()
        self.label.place_forget()
        self.button.place_forget()  
        self.bg_label.place(relx=0.58, rely=0.45, anchor="center")
        self.button = ctk.CTkButton(self, text="Settings", command=self.configureScreen)
        self.button.place(relx=0.5, rely=0.9, anchor="center", fg_color="#7cabf7")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("350x350")
        self.maxsize(350, 350)
        self.minsize(350, 350)
        self.resizable(False, False)
        self.grid_rowconfigure(0, weight=1)  # configure grid system
        self.grid_columnconfigure(0, weight=1)

        self.my_frame = MyFrame(master=self)
        self.my_frame.grid(row=0, column=0, padx=0, pady=0, sticky="nsew")



app = App()
app.mainloop()