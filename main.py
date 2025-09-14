import qrcode
import customtkinter as ctk


def gerar_qr():    
    a = inserir.get()

    if a != "":
        img = qrcode.make(a)
        img.save(f"qrcode{a}.png")
        resultado.configure(text="imagem gerada com sucesso!", text_color="green")
    else:
        resultado.configure(text="Você deve preencher todos os campos.", text_color="red")




#aparencia
ctk.set_appearance_mode("system")

#configuraçao inicial

app = ctk.CTk()
app.title("Gerador de QRCode")
app.geometry("400x200")

#campos
txt = ctk.CTkLabel(app,text="Gerador QR Code", font=("",20))
txt.pack(pady=20)

inserir = ctk.CTkEntry(app, placeholder_text="Link/Texto", width=300, corner_radius=2, border_width=1)
inserir.pack()

botao = ctk.CTkButton(app,text="Gerar",command=gerar_qr, width=100, fg_color="#2B8AD8", hover_color="#2D72AA", corner_radius=20)
botao.pack(pady=10)

resultado = ctk.CTkLabel(app,text="")
resultado.pack(pady=10)

#inicializar
app.mainloop()