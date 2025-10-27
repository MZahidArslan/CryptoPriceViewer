from tkinter import messagebox
import requests
import tkinter as tk



def click():
    user_input=data_input.get()
    def get_crypto_data():
        response = requests.get("https://raw.githubusercontent.com/atilsamancioglu/K21-JSONDataSet/master/crypto.json")
        #istek atacağımız adresi yukarıdaki gibi tanımladık
        if response.status_code == 200:#http kodu 200 ise başarılı istek demektir
            crypto_data = response.json()#json formatında bir değişkene atadık ve aşşağıda değişkeni return ettik
            return crypto_data


    crypto_response=get_crypto_data()
    found = False
    for crypto_data in get_crypto_data():
        if crypto_data['currency'].lower() == user_input.lower(): #kullanıcının girdiği veriyle eşleşeni bulup aşşağıda değerini yazdırdık
            info_crypto=tk.Label(window,text=f"{crypto_data['currency']} - {crypto_data['price']}")
            info_crypto.place(x=200,y=120)
            found = True
            break

    if not found:
        messagebox.showerror(title="Hata", message="Lütfen geçerli bir kripto para giriniz.")



window = tk.Tk()
window.title("Crypto Price Calculator",)
window.geometry("400x300")

baslık = tk.Label(window, text="Crypto Price Calculator",font=('Arial',14,'bold'))
baslık.pack(side=tk.TOP)

enter_crypto = tk.Label(window, text="Enter the Crypto :")
enter_crypto.place(x=30, y=50)

data_input = tk.Entry(width=36)
data_input.place(x=130, y=50)

click_button = tk.Button(window, text="Search", width=30, command=click)
click_button.place(x=130, y=80)
window.mainloop()