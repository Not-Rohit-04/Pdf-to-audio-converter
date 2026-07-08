import tkinter as tk

class PDFtoAudioApp():
    def __init__(self,root):
        self.root = root
        self.root.title('PDF To Audio')
        self.root.minsize(300,200)
        self.root.config(padx=20,pady=20,bg='#9FA1FF')
        
        self.title = tk.Label(self.root,text='PDF TO AUDIO',bg='#9FA1FF',font=('Garamond',18,'bold'))
        self.title.grid(row=0,column=1,padx=20,pady=20)
        
        self.file_label = tk.Label(self.root,text='No File Selected',bg='#9FA1FF',font=('Nunito',13,'italic'))
        self.file_label.grid(row=1,column=1,padx=20,pady=20)
        
        self.add_button = tk.Button(text='Add File')
        self.add_button.config(width=15,bg='#AEE2FF')
        self.add_button.grid(row=2,column=0,padx=20,pady=20)
        
        self.convert_button = tk.Button(text='Convert')
        self.convert_button.config(state='disabled',width=15,bg='#AEE2FF')
        self.convert_button.grid(row=2,column=3,padx=20,pady=20)
        
        
if __name__ == '__main__':
    root = tk.Tk()
    app = PDFtoAudioApp(root)
    root.mainloop()