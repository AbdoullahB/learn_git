import tkinter as tk

# Chaque étape : une question et ses choix (texte du bouton -> étape suivante)
# Une étape sans choix est une fin.
etapes = {
    "debut": ("Tu as faim ?", {"Oui": "sucre", "Non": "fin_non"}),
    "sucre": ("Plutôt sucré ou salé ?", {"Sucré": "fin_sucre", "Salé": "fin_sale"}),
    "fin_non": ("Alors va coder ! 💻", {}),
    "fin_sucre": ("Mange une crêpe ! 🥞", {}),
    "fin_sale": ("Mange une pizza ! 🍕", {}),
}


def afficher(nom):
    question, choix = etapes[nom]
    label.config(text=question)

    for bouton in cadre.winfo_children():
        bouton.destroy()

    for texte, suivant in choix.items():
        tk.Button(cadre, text=texte, width=10,
                  command=lambda s=suivant: afficher(s)).pack(side="left", padx=5)

    if not choix:
        tk.Button(cadre, text="Recommencer",
                  command=lambda: afficher("debut")).pack()


fenetre = tk.Tk()
fenetre.title("Algo à choix")
fenetre.geometry("300x150")

label = tk.Label(fenetre, text="", font=("Arial", 14))
label.pack(pady=20)

cadre = tk.Frame(fenetre)
cadre.pack()

afficher("debut")
fenetre.mainloop()
