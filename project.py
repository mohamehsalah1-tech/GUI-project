from tkinter import *
import webbrowser

def openfacebook():
    webbrowser.open("https://www.facebook.com/")
def openYoutube():
    webbrowser.open("https://www.youtube.com/")
def openinstgram():     
    webbrowser.open("https://www.instgram.com/")
def myfunction():
    link = mytext.get()
    webbrowser.open(link)


myframe=Tk()

myframe.geometry("500x400")

myframe.title("App")

mylabel=Label(myframe,text="Welcome to my App",font="Arial 20 bold ",fg="blue") 
mylabel.pack(pady=20) 

mytext=Entry(myframe,width=40)
mytext.pack(pady=10)
mybutton=Button(myframe,text="Search",fg="white",bg="gray",font="helvetica 12 bold" ,command=myfunction)
mybutton.pack()
facebookbutton=Button(myframe,text="Facebook",fg="white",bg="blue",font="helveticea 12 bold",command=openfacebook)

Youtubebutton =Button(myframe,text="Youtube",fg="white",bg="red",font="helveticea 12 bold",command=openYoutube)

instgrambutton=Button(myframe,text="Instgram",fg="white",bg="purple",font="helveticea 12 bold",command=openinstgram)

facebookbutton.pack(pady=20)
Youtubebutton.pack(pady=20)
instgrambutton.pack(pady=20)
myframe.mainloop()

