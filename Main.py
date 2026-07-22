import customtkinter as ctk
import json
import os


# ================= SETTINGS =================

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

FILE = "notes.json"


# ================= DATA =================

def load_notes():

    if os.path.exists(FILE):

        try:
            with open(FILE, "r") as file:
                data = json.load(file)

                if isinstance(data, list):
                    return data

        except:
            pass

    return []


def save_notes():

    with open(FILE, "w") as file:
        json.dump(notes, file, indent=4)



notes = load_notes()



# ================= FUNCTIONS =================


def refresh_notes():

    for widget in notes_frame.winfo_children():
        widget.destroy()


    search = search_box.get().lower()


    row = 0
    col = 0


    for note in notes:


        title = note["title"]
        content = note["content"]


        if search:

            if search not in title.lower() and search not in content.lower():
                continue



        card = ctk.CTkFrame(
            notes_frame,
            width=250,
            height=180,
            corner_radius=15
        )


        card.grid(
            row=row,
            column=col,
            padx=15,
            pady=15
        )


        card.grid_propagate(False)



        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial",18,"bold")
        )


        title_label.pack(
            anchor="w",
            padx=15,
            pady=10
        )



        content_label = ctk.CTkLabel(
            card,
            text=content[:80],
            wraplength=210,
            justify="left"
        )


        content_label.pack(
            padx=15
        )



        button_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        button_frame.pack(
            side="bottom",
            pady=10
        )



        edit_btn = ctk.CTkButton(
            button_frame,
            text="✏ Edit",
            width=80,
            command=lambda n=note: open_editor(n)
        )


        edit_btn.pack(
            side="left",
            padx=5
        )



        delete_btn = ctk.CTkButton(
            button_frame,
            text="🗑",
            width=50,
            fg_color="red",
            hover_color="#990000",
            command=lambda n=note: delete_note(n)
        )


        delete_btn.pack(
            side="left",
            padx=5
        )



        col += 1

        if col == 4:
            col = 0
            row += 1





def open_editor(note=None):

    window = ctk.CTkToplevel(root)

    window.title("Edit Note")
    window.geometry("600x500")

    # Keep editor above main window
    window.lift()
    window.focus_force()
    window.grab_set()


    title_entry = ctk.CTkEntry(
        window,
        width=500,
        height=40,
        placeholder_text="Note title"
    )

    title_entry.pack(
        pady=20
    )


    content_box = ctk.CTkTextbox(
        window,
        width=500,
        height=250
    )


    content_box.pack()



    if note:

        title_entry.insert(
            0,
            note["title"]
        )

        content_box.insert(
            "1.0",
            note["content"]
        )



    def save():

        title = title_entry.get().strip()

        content = content_box.get(
            "1.0",
            "end"
        ).strip()


        if title == "":
            return



        if note:

            note["title"] = title
            note["content"] = content


        else:

            notes.append(
                {
                    "title": title,
                    "content": content
                }
            )


        save_notes()

        refresh_notes()

        window.destroy()



    save_btn = ctk.CTkButton(
        window,
        text="💾 Save",
        command=save
    )

    save_btn.pack(
        pady=20
    )





def delete_note(note):

    notes.remove(note)

    save_notes()

    refresh_notes()





# ================= UI =================


root = ctk.CTk()

root.title("Note Flow (Zorro)")

root.geometry("1100x700")



header = ctk.CTkFrame(root)

header.pack(
    fill="x",
    padx=10,
    pady=10
)



logo = ctk.CTkLabel(
    header,
    text="📝 NOTE FLOW",
    font=("Arial",25,"bold")
)


logo.pack(
    side="left",
    padx=20
)



search_box = ctk.CTkEntry(
    header,
    width=350,
    height=40,
    placeholder_text="🔍 Search"
)


search_box.pack(
    side="left",
    padx=30
)


search_box.bind(
    "<KeyRelease>",
    lambda e: refresh_notes()
)




add_btn = ctk.CTkButton(
    header,
    text="➕ Add Note",
    command=lambda: open_editor()
)


add_btn.pack(
    side="right",
    padx=20
)



notes_frame = ctk.CTkScrollableFrame(root)

notes_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)



refresh_notes()


root.mainloop()