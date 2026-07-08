import tkinter as tk
from pathlib import Path
from tkinter import filedialog,messagebox
from PyPDF2 import PdfReader
from gtts import gTTS

home_dir = str(Path.home())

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
        
        self.add_button = tk.Button(text='Add File',command=self.open_file)
        self.add_button.config(width=15,bg='#AEE2FF')
        self.add_button.grid(row=2,column=0,padx=20,pady=20)
        
        self.convert_button = tk.Button(text='Convert')
        self.convert_button.config(state='disabled',width=15,bg='#AEE2FF',command=self.convert_file)
        self.convert_button.grid(row=2,column=3,padx=20,pady=20)
        
    def open_file(self):
        pdf_file = filedialog.askopenfilename(initialdir=home_dir,title='Select a PDF file',filetypes=[('PDF Files',"*.pdf")])
        if pdf_file :
            file_name = Path(pdf_file).name
            self.file_label.config(text=f'File to convert: {file_name}')
            reader = PdfReader(pdf_file)
            self.final_text = ""
            for page in reader.pages:
                extracted_text = page.extract_text()
                if extracted_text is not None:
                    self.final_text += extracted_text
            self.convert_button.config(state='normal')
                    
    def convert_file(self):
        file_path = filedialog.asksaveasfilename(defaultextension='.mp3',initialdir=home_dir,filetypes=[("Audio Files", "*.mp3"), ("All Files", "*.*")],
                    title="Save your TTS audio")
        if file_path:
            text_to_convert = (self.final_text).strip()
            if not text_to_convert :
                return messagebox.showerror('Error','NO readable text in Pdf')
            else:
                try:
                    tts = gTTS(text=text_to_convert,lang='en',slow=False)
                    tts.save(file_path)    
                    messagebox.showinfo("Success", "Audio file created successfully!")
                    self.file_label.config(text="No File Selected")
                    self.final_text = ""
                    self.convert_button.config(state="disabled")
                except OSError:
                    messagebox.showerror('Error','Pdf has no readable items.')
                except Exception as e:
                    messagebox.showerror('Error',f'Something went wrong\n\n{e}')
                    
        
if __name__ == '__main__':
    root = tk.Tk()
    app = PDFtoAudioApp(root)
    root.mainloop()