import tkinter as tk

root = tk.Tk()

root.title("New App")
root.geometry("600x400")
root.resizable(width=False, height=False)



# demo data
hook_size_list = ['4','3','2','1','1/0','2/0','3/0','4/0','5/0']





# Widgets
## Frames
### main frame
mainFrame = tk.Frame(root, width=600, height=400, bg='lightgrey')
mainFrame.pack()
mainFrame.pack_propagate(False)

## header frame
headerFrame = tk.Frame(mainFrame, width=600, height=50, bg='lightgrey')
headerFrame.pack(side='top')

## body frame
bodyFrame = tk.Frame(mainFrame, width=600, height=300, bg='grey')
bodyFrame.pack(side='top')
bodyFrame.pack_propagate(False)

hookFrame = tk.Frame(bodyFrame, width=100, height=200, bg='grey')
hookFrame.pack(side='left',padx=10, pady=0)
hookFrame.pack_propagate(False)

## footer frame
footerFrame = tk.Frame(mainFrame, width=600, height=50, bg='lightgrey')
footerFrame.pack(side='bottom')




## buttons
exitButton = tk.Button(footerFrame, text='Exit', width=10)
exitButton.pack(side="right", pady=5, padx=10)

confirmButton = tk.Button(footerFrame, text='Confirm', width=10)
confirmButton.pack(side='left', pady=10)

selectHookLabel = tk.Label(bodyFrame)


hookListbox = tk.Listbox(hookFrame, selectmode=tk.SINGLE , width=100, height=200 ,bg='white')
hookListbox.pack(side='left', padx=5)
hookListbox.insert(tk.END, *hook_size_list)





root.mainloop()