from tkinter import*
import tkinter as tk
from tkinter import PhotoImage

data_t=""
dis= ""
total=""
Entry_data=''
sq=""


#7 btn
def num7(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis)


#8 btn
def num8(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis)


#9 btn
def num9(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis)
    
    
#6 btn
def num6(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis)
    
    
#5 btn
def num5(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis) 
    
    
#4btn
def num4(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis) 
    
    
#3 btn
def num3(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis) 
    

#2 btn
def num2(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis) 

    
#1 btn   
def num1(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis)   


#0 btn  
def num0(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis)


# operator 
def num(numbers):
    global dis
    dis=dis+str(numbers)
    data_t.set(dis)
       

#====
def equal():
    global Entry_data
    global total
    Entry_data=data_t.get()
    total=str(eval(Entry_data))
    data_t.set(total)


# clear
def AC():
    global dis
    dis =""
    data_t.set(dis)

    
# multi
def btn_multi(num):
    global dis
    dis=dis+str(num)
    data_t.set(dis)


# backspace <<
def backspace():
    global dis
    dis=dis[0:len(dis)-1]
    data_t.set(dis)        
 

#btn square
def square():
    global sq
    sq=int(data_t.get())*int(data_t.get())
    data_t.set(sq)


#exponent btn
def exponent(a):
    global dis
    dis=data_t.get()+str(a)
    data_t.set(dis)



def float(n):
    global dis
    dis=dis+str(n)
    data_t.set(dis)



maurya=Tk()
maurya.title("simple calci")
maurya.geometry("360x361+500+200")
maurya.configure(bg='#faf8e6')
data_t=tk.StringVar() 

 


display=Entry(maurya,textvariable=data_t,bd=25,bg="powder blue",justify="right",font=("Arial",15,"bold italic"))
display.grid(row=0,columnspan=4)
display.place(x=705,y=100)

#button of 7 number
btn7=Button(maurya,text="7",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num7(7))
btn7.grid(row=1,column=0)
btn7.place(x=700,y=180)

#button of 8 number
btn8=Button(maurya,text="8",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda: num8(8))
btn8.grid(row=1,column=1)
btn8.place(x=770,y=180)

#button of 9 number
btn9=Button(maurya,text="9",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda: num9(9))
btn9.grid(row=1,column=2)
btn9.place(x=840,y=180)

#button of addition
btn_add=Button(maurya,text="+",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num('+'))
btn_add.grid(row=1,column=3)
btn_add.place(x=910,y=180)
 
#button of 4 number
btn4=Button(maurya,text="4",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num4(4))
btn4.grid(row=2,column=0)
btn4.place(x=700,y=230)


#button of 5 number
btn5=Button(maurya,text="5",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda: num5(5))
btn5.grid(row=2,column=1)
btn5.place(x=770,y=230)


#button of 6 number
btn6=Button(maurya,text="6",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda: num6(6))
btn6.grid(row=2,column=2)
btn6.place(x=840,y=230)


#button of substraction
btn_sub=Button(maurya,text="-",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num('-'))
btn_sub.grid(row=2,column=3)
btn_sub.place(x=910,y=230)


#button of 1 number
btn1=Button(maurya,text="1",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num1(1))
btn1.grid(row=3,column=0)
btn1.place(x=700,y=280)


#button of 2 number
btn2=Button(maurya,text="2",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num2(2))
btn2.grid(row=3,column=1)
btn2.place(x=770,y=280)
 

#button of 3 number
btn3=Button(maurya,text="3",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda: num3(3))
btn3.grid(row=3,column=2)
btn3.place(x=840,y=280)


#button of multiplication
btn_multi=Button(maurya,text="x",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num('*'))
btn_multi.grid(row=3,column=3)
btn_multi.place(x=910,y=280) 


#button of 0 number
btn0=Button(maurya,text="0",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num0(0))
btn0.grid(row=3,column=1)
btn0.place(x=700,y=330)
 

#button of clear
btn_AC=Button(maurya,text="AC",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:AC())
btn_AC.grid(row=3,column=1)
btn_AC.place(x=770,y=330)


#button of equal
btn_equal=Button(maurya,text="=",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:equal())
btn_equal.grid(row=3,column=1)
btn_equal.place(x=840,y=330)


#button of division
btn_div=Button(maurya,text="÷",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:num('/'))
btn_div.grid(row=3,column=1)
btn_div.place(x=910,y=330)


#button of backspace
btn_backspace=Button(maurya,text="<<",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:backspace())
btn_backspace.grid(row=4,column=3)
btn_backspace.place(x=770,y=380)


#button of square
btn_square=Button(maurya,text="x²",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:square())
btn_square.grid(row=4,column=2)
btn_square.place(x=840,y=380)


#btn of exponent
btn_exponent=Button(maurya,text="^",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:exponent('**'))
btn_exponent.grid(row=4,column=2)
btn_exponent.place(x=700,y=380)



btn_float=Button(maurya,text=".",font=("Aerial",8,"bold italic"),bd=10,height=2,width=6,bg='lavender',command=lambda:float('.'))
btn_float.grid(row=3,column=1)
btn_float.place(x=910,y=380)


t=Label(maurya,text='project\n''by\n' 'sushil kumar') 
t.config(font=("courier",25),bg='#faf8e6')
t.pack()
t.place(x=750,y=650)



t=Label(maurya,text='student\n''of\n''B.C.A 3rd sem')
t.config(font=("courier",25),bg='#faf8e6')
t.pack()
t.place(x=700,y=500)



 
  
maurya.mainloop()  