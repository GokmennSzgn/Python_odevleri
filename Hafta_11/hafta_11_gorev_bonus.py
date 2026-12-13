# Ad Soyad: [Adınız Soyadınız]
# Numara: [Öğrenci Numaranız]
# Tarih: 2026-12-13
# Açıklama: Bonus - Tkinter ile 3x3 Düğmeli XOX Oyunu

import tkinter as tk
from tkinter import messagebox


class XOXOyunu:
    """3x3 iki boyutlu tahta üzerinde XOX oyununu yöneten arayüz sınıfı."""

    def __init__(self):
        """Pencereyi, tahtayı ve 3x3 düğme ızgarasını oluşturur."""
        self.p = tk.Tk()
        self.p.title("XOX Oyunu")

        self.sira = "X"
        self.tahta = [[""] * 3 for _ in range(3)]
        self.dugmeler = [[None] * 3 for _ in range(3)]

        for i in range(3):
            for j in range(3):
                btn = tk.Button(
                    self.p,
                    text="",
                    width=6,
                    height=3,
                    font=("Arial", 16, "bold"),
                    command=lambda r=i, c=j: self.hamle_yap(r, c),
                )
                btn.grid(row=i, column=j, padx=3, pady=3)
                self.dugmeler[i][j] = btn

    def kazanan_kontrol(self):
        """8 hat (3 satır, 3 sütun, 2 köşegen) üzerinden kazanan oyuncuyu döndürür."""
        hatlar = []
        for i in range(3):
            hatlar.append([self.tahta[i][0], self.tahta[i][1], self.tahta[i][2]])
            hatlar.append([self.tahta[0][i], self.tahta[1][i], self.tahta[2][i]])
        hatlar.append([self.tahta[0][0], self.tahta[1][1], self.tahta[2][2]])
        hatlar.append([self.tahta[0][2], self.tahta[1][1], self.tahta[2][0]])

        for hat in hatlar:
            if hat[0] != "" and hat[0] == hat[1] == hat[2]:
                return hat[0]
        return None

    def tahta_dolu_mu(self):
        """Tahtada boş hücre kalıp kalmadığını döndürür."""
        return all(self.tahta[i][j] != "" for i in range(3) for j in range(3))

    def sifirla(self):
        """Oyun bittiğinde tahtayı ve düğmeleri yeni el için temizler."""
        self.sira = "X"
        self.tahta = [[""] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                self.dugmeler[i][j].config(text="")

    def hamle_yap(self, r, c):
        """Tıklanan hücreye hamle yapar, 8 hattı denetler ve sırayı değiştirir."""
        if self.tahta[r][c] != "":
            return

        self.tahta[r][c] = self.sira
        self.dugmeler[r][c].config(text=self.sira)

        kazanan = self.kazanan_kontrol()
        if kazanan is not None:
            messagebox.showinfo("Oyun Bitti", f"Kazanan: {kazanan}")
            self.sifirla()
            return

        if self.tahta_dolu_mu():
            messagebox.showinfo("Oyun Bitti", "Beraberlik!")
            self.sifirla()
            return

        self.sira = "O" if self.sira == "X" else "X"

    def baslat(self):
        """Tkinter olay döngüsünü başlatır."""
        self.p.mainloop()


if __name__ == "__main__":
    XOXOyunu().baslat()