from tkinter import *#import everything from tkinter
from tkinter.colorchooser import askcolor#this is a tool of tkinter allowing you to choose colors because of this the color selection popup will be there
from tkinter import ttk#advanced and professional version of tkinter
import tkinter as tk #nickname for tkinter easier to call in future
from tkinter import filedialog#this library helps to open the window of file selection it helps python to open the select file when you click on add image button 
import os#helps you to interact with files,folders and directories

#these lines below tell python to create a blank window 
root=Tk()#it initialises the window or creates a empty window
root.title("WHITEBOARD")#name of the window the top left corner(will appear as "WHITEBOARD" in top left corner)
root.geometry("1050x570+150+50")#defines the size of the window you created 1050x570 is the length and breadth of the window and 150+50 tells how far the window will be from the x and y axis
root.config(bg="#f2f3f5")#white background so it looks different otherwise window will be gray default
root.resizable(False,False)#user cannot change the size on his own i have restricted that.otherwise it will ruin the layout




current_x=0
current_y=0
color="black"#default color of the pen 

def locate_xy(work):
    global current_x,current_y
    current_x=work.x
    current_y=work.y
    
def addline(work):
    global current_x,current_y
    
    canvas.create_line((current_x,current_y,work.x,work.y),width=get_current_value(),
                       fill= color,capstyle=ROUND,smooth=True)
    current_x,current_y = work.x,work.y

#this program changes color whenever you click color box
def show_color(new_color): #on click of the color box  
    global color
    
    color=new_color#color changes
    
def new_canvas():
    canvas.delete("all")
    display_pallete()

def insertimage():
    global f_img
    filename = filedialog.askopenfilename(
        initialdir=os.getcwd(),#decides the default directory
        title="Select Image File",#name of the filedialog window or the window from which you choose file (on top left corner near the logo)
        filetypes=(("PNG files","*.png"),("All files","*.*"))#specifies which file format will be chosen
    )
    if filename:
        f_img = tk.PhotoImage(file=filename)#whenever you click on open it will load the image in the board or in the program
        canvas.create_image(180, 50, image=f_img)#will show the image in the canvas when you will select the open option initial position is top right corner
        canvas.bind("<B1-Motion>", my_callback)#whenever you will drag the mouse across the board the image will follow the cursor almost like a trail 

def my_callback(event):
    canvas.create_image(event.x, event.y, image=f_img)#wherever the mouse will go the image follows it and creates its copies 


#icon
image_icon=PhotoImage(file='logo.png')#sets the photo  of the icon of the window(top left corner)
root.iconphoto(False,image_icon)


#display sidebar icons and what it does 
 
color_box=PhotoImage(file="color section.png")   #defines a color section the place on the side from where you choose color the image is oval and white
Label(root,image=color_box,bg="#f2f3f5").place(x=10,y=20)#because of this you get that oval white background and this"label" is a widget this means this is used to show the pallete and erase option and add image option
#it is placed on the leftmost part of the whole window

#eraser icon(will clear the whiteboard and give you new canvas)
eraser=PhotoImage(file="eraser.png")#here we define a eraser element which has a photo of eraser.png and the job of this code is to bring eraser.png to the program
Button(root,image=eraser,bg="#f2f3f5",command=new_canvas).place(x=30,y=400)#again where it will be placed it will be placed inside the oval color section and this will show a button with eraser.png photo on the button

#add image icon(will add image from your folder )
importimage=PhotoImage(file="addimage.png")#again we create a add image button which will be placed in that oval and the line 77 tells python to how to make the buttons work 
Button(root,image=importimage,bg="white",command=insertimage).place(x=30,y=450)
#color pallete
colors=Canvas(root,bg="#fff",width=37,height=300,bd=0)
colors.place(x=30,y=60)

def display_pallete():
    id=colors.create_rectangle((10,10,30,30),fill="black")
    colors.tag_bind(id,'<Button-1>',lambda x: show_color('black'))
   #creates the  
    
    id=colors.create_rectangle((10,40,30,60),fill="aqua")
    colors.tag_bind(id,'<Button-1>',lambda x: show_color('aqua'))
    
    id=colors.create_rectangle((10,70,30,90),fill="gray")
    colors.tag_bind(id,'<Button-1>',lambda x:   show_color('gray'))
    
    id=colors.create_rectangle((10,100,30,120),fill="red")
    colors.tag_bind(id,'<Button-1>',lambda x: show_color('red'))
    
    id=colors.create_rectangle((10,130,30,150),fill="brown")
    colors.tag_bind(id,'<Button-1>',lambda x: show_color('brown'))
    
    id=colors.create_rectangle((10,160,30,180),fill="orange")
    colors.tag_bind(id,'<Button-1>',lambda x: show_color('orange'))
    
    id=colors.create_rectangle((10,190,30,210),fill="green")
    colors.tag_bind(id,'<Button-1>',lambda x: show_color('green'))
    
    id=colors.create_rectangle((10,220,30,240),fill="blue")
    colors.tag_bind(id,'<Button-1>',lambda x: show_color('blue'))
    
    id=colors.create_rectangle((10,250,30,270),fill="purple")
    colors.tag_bind(id,'<Button-1>',lambda x: show_color('purple'))

    
display_pallete()




#canvas
canvas=Canvas(root,width=930,height=500,background="white",cursor="Hand2")
canvas.place(x=100,y=10)

canvas.bind("<Button-1>",locate_xy)
canvas.bind("<B1-Motion>",addline)

#############slider(pen thickness)############

current_value=tk.DoubleVar()
#will display the number that depicts the value changed after user slides the slider (till 2 decimal)
def get_current_value():
    return '{:.2f}'.format(current_value.get())
#what will happen when user slides or changes the value of slider(it will print the changed value)
def slider_changed(event):
    value_label.configure(text=get_current_value())
    ##creates a slider which control thickness of the pen 
slider=ttk.Scale(root,from_=0,to=100,orient="horizontal",command=slider_changed,variable=current_value)
slider.place(x=30,y=530)
#when you slide through the slider the with this code the value will change and reduce accordingly
value_label=ttk.Label(root,text=get_current_value())
value_label.place(x=27,y=550)

#this line will make the window for user interaction and keep it running
root.mainloop()