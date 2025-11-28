from guizero import App, Text, TextBox, ListBox, Picture, Box

app = App("the diep vien")

def doimau():
    textbox1.text_color = listbox.value
    textbox2.text_color = listbox.value
    textbox3.text_color = listbox.value
    textbox4.text_color = listbox.value

box1 = Box(app, layout="grid")

anh = Picture(box1, image="gd.png", grid=[0,0], width=100, height=100)

box = Box(box1, grid=[1,0], layout="grid")

chu = Text(box, text ="Ho va ten: ", grid=[0,0])

textbox1 = TextBox(box, width=30, grid=[1,0])

chu = Text(box, text ="Nam sinh", grid=[0,1])

textbox2 = TextBox(box, width=30, grid=[1,1])

chu = Text(box, text ="Dia chi", grid=[0,2])

textbox3 = TextBox(box, width=30, grid=[1,2])

chu = Text(box, text ="Bi danh", grid=[0,3])

textbox4 = TextBox(box, width=30, grid=[1,3])

listbox = ListBox(box1, items=["red", "green", "black", "blue"], command = doimau, grid=[2,0], width=100, height=94)
app.display()