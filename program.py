
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse
import numpy as np

# Konfiguracja strony Streamlit
st.set_page_config(page_title="Świąteczny Generator Mikołaja", layout="centered")
st.title("🎅 Świąteczny Generator Mikołaja")
st.write("Dostosuj parametry obrazka za pomocą panelu bocznego i wygeneruj własną kartkę świąteczną!")

# PANEL BOCZNY - KONTROLKI
st.sidebar.header("Ustawienia")

# 1. Wybór koloru skóry
skin_color = st.sidebar.color_picker("Wybierz kolor skóry Mikołaja", "#F2C49B")

# Obliczenie ciemniejszego odcienia dla uszu i dłoni na podstawie wybranego koloru skóry
# (Dla uproszczenia w Streamlit dajemy jeden kolor, ale możemy też lekko go przyciemnić programowo
# lub użyć tego samego do detali)
detail_skin_color = st.sidebar.color_picker("Wybierz kolor detali skóry (uszy, dłonie, nos)", "#E8AD82")

# 2. Liczba gwiazdek na niebie
num_stars = st.sidebar.slider("Liczba małych gwiazdek", min_value=10, max_value=200, value=90, step=10)

# 3. Liczba prezentów
num_presents = st.sidebar.slider("Liczba prezentów pod choinką", min_value=0, max_value=4, value=4, step=1)

# GENEROWANIE WYKRESU
fig, ax = plt.subplots(figsize=(10, 10))
ax.set_xlim(0, 12)
ax.set_ylim(0, 12)
ax.set_aspect('equal')
ax.set_facecolor('#102746')
fig.patch.set_facecolor('#102746')

# Funkcje pomocnicze do rysowania
def kolo(x, y, r, kolor, obrys=None, grubosc=1):
    ax.add_patch(Circle((x, y), r, facecolor=kolor,
                        edgecolor=obrys, linewidth=grubosc))

def prostokat(x, y, szer, wys, kolor, obrys=None, kat=0):
    ax.add_patch(Rectangle((x, y), szer, wys,
                           facecolor=kolor, edgecolor=obrys,
                           angle=kat, linewidth=1.5))

def elipsa(x, y, szer, wys, kolor, kat=0):
    ax.add_patch(Ellipse((x, y), szer, wys,
                         angle=kat, facecolor=kolor,
                         edgecolor='none'))

def trojkat(punkty, kolor, obrys=None):
    ax.add_patch(Polygon(punkty, closed=True,
                         facecolor=kolor, edgecolor=obrys,
                         linewidth=1.5))

# TŁO - GWIAZDY I ŚNIEG (dynamiczna liczba kontrolowana przez suwak)
np.random.seed(10)
for i in range(num_stars):
    x_star = np.random.uniform(0, 12)
    y_star = np.random.uniform(0, 12)
    kolo(x_star, y_star, np.random.uniform(0.015, 0.045), '#FFFFFF')

# Duże żółte gwiazdy
for x_star, y_star in [(1,10), (3,8.5), (10.5,10.5), (11,7.8), (1.5,5.5), (9.5,4.5), (5.5,11), (7.5,9.5)]:
    ax.scatter(x_star, y_star, marker='*', s=180, color='#FFD95A', zorder=2)

# CHOINKI
for x_tree, y_tree, skala in [(0.8,1,1), (2,1.2,0.8), (10.5,1,1), (11.4,1.5,0.7)]:
    prostokat(x_tree-0.09, y_tree, 0.18, 0.7*skala, '#754323')
    trojkat([(x_tree-0.9*skala,y_tree+0.5*skala), (x_tree,y_tree+2.3*skala), (x_tree+0.9*skala,y_tree+0.5*skala)], '#087A50')
    trojkat([(x_tree-0.75*skala,y_tree+1.05*skala), (x_tree,y_tree+2.7*skala), (x_tree+0.75*skala,y_tree+1.05*skala)], '#119B63')
    for dx, dy in [(-0.4,1.1),(0.3,1.5), (-0.2,1.9),(0.4,0.9)]:
        kolo(x_tree+dx*skala,y_tree+dy*skala, 0.09*skala,'#FFD43B')

# MIKOŁAJ - NOGI
elipsa(5.1, 2.0, 1.4, 0.7, '#171717')
elipsa(7.0, 2.0, 1.4, 0.7, '#171717')

# CIAŁO - CZERWONY STRÓJ
elipsa(6.05, 4.1, 4.1, 4.3, '#C8202B')

# BIAŁE OBSZYCIE STROJU
elipsa(6.05, 2.35, 3.8, 0.55, '#FFFFFF')

# PASEK
prostokat(4.05, 3.55, 4.0, 0.42, '#222222')
prostokat(5.65, 3.43, 0.8, 0.65, '#E8B83D', '#7B5210')
prostokat(5.85, 3.58, 0.4, 0.35, '#C8202B')

# GUZIKI
for y_button in [4.5,5.2,5.9]:
    kolo(6.05,y_button,0.09,'#FFD54A')

# RĘCE
elipsa(3.9,4.8,1.0,2.4,'#C8202B',-25)
elipsa(8.2,4.8,1.0,2.4,'#C8202B',25)

# MANKIETY
elipsa(3.48,3.8,0.8,0.45,'#FFFFFF',-25)
elipsa(8.62,3.8,0.8,0.45,'#FFFFFF',25)

# DŁONIE (Używa koloru detali skóry)
kolo(3.35,3.45,0.36, detail_skin_color)
kolo(8.75,3.45,0.36, detail_skin_color)

# TWARZ (Używa wybranego z palety koloru skóry)
kolo(6.05,8.0,1.55, skin_color)

# USZY (Używa koloru detali skóry)
kolo(4.55,7.95,0.32, detail_skin_color)
kolo(7.55,7.95,0.32, detail_skin_color)

# RUMIEŃCE
kolo(5.1,7.75,0.23,'#ED8B83')
kolo(7.0,7.75,0.23,'#ED8B83')

# OCZY
kolo(5.55,8.35,0.11,'#222222')
kolo(6.55,8.35,0.11,'#222222')
kolo(5.58,8.39,0.035,'#FFFFFF')
kolo(6.58,8.39,0.035,'#FFFFFF')

# NOS (Używa koloru detali skóry)
kolo(6.05,7.95,0.22, '#D77B65')

# BRODA
elipsa(6.05,6.65,2.7,2.0,'#FFFFFF')
kolo(5.15,6.9,0.6,'#FFFFFF')
kolo(6.95,6.9,0.6,'#FFFFFF')

trojkat([(4.9,6.8),(7.2,6.8),(6.05,4.9)], '#FFFFFF')

# WĄSY
elipsa(5.65,7.45,0.9,0.42,'#FFFFFF',20)
elipsa(6.45,7.45,0.9,0.42,'#FFFFFF',-20)

# CZAPKA
trojkat([(4.6,9.05),(7.5,9.05), (5.35,11.0)],'#D51F2A')
elipsa(6.4,10.2,1.4,0.55,'#D51F2A',-35)
elipsa(6.05,9.1,3.2,0.55,'#FFFFFF')

# POMPON
kolo(5.25,10.95,0.38,'#FFFFFF')
for x_pomp, y_pomp in [(5.0,11.1),(5.5,11.15), (5.1,10.8),(5.45,10.85)]:
    kolo(x_pomp, y_pomp, 0.13, '#FFFFFF')

# WOREK Z PREZENTAMI
elipsa(9.4,5.7,2.0,2.8,'#A66A35',-20)
elipsa(9.35,7.05,1.4,0.4,'#E7B84C',-15)
elipsa(9.4,7.35,0.5,0.35,'#E7B84C')
for x_decor, y_decor in [(8.9,5.5),(9.7,5.0),(9.8,6.0)]:
    kolo(x_decor, y_decor, 0.1, '#F6D36A')

# PREZENTY (rysowane dynamicznie na podstawie wyboru użytkownika)
presents_list = [
    # 1. Prezent czerwony
    lambda: (prostokat(1.0, 2.0, 1.3, 1.0, '#D92E36'),
             prostokat(1.55, 2.0, 0.2, 1.0, '#FFD64F'),
             prostokat(1.0, 2.4, 1.3, 0.2, '#FFD64F'),
             kolo(1.45, 3.15, 0.22, '#FFD64F'),
             kolo(1.75, 3.15, 0.22, '#FFD64F')),
    # 2. Prezent zielony
    lambda: (prostokat(8.8, 1.7, 1.3, 1.0, '#159B65'),
             prostokat(9.35, 1.7, 0.2, 1.0, '#FFD64F'),
             prostokat(8.8, 2.15, 1.3, 0.2, '#FFD64F'),
             kolo(9.3, 2.85, 0.18, '#FFD64F'),
             kolo(9.6, 2.85, 0.18, '#FFD64F')),
    # 3. Prezent niebieski
    lambda: (prostokat(2.4, 1.4, 1.2, 0.9, '#3489CF'),
             prostokat(2.9, 1.4, 0.2, 0.9, '#FFFFFF'),
             prostokat(2.4, 1.8, 1.2, 0.18, '#FFFFFF')),
    # 4. Dodatkowy prezent fioletowy
    lambda: (prostokat(9.7, 3.0, 1.1, 0.8, '#9B59B6'),
             prostokat(10.15, 3.0, 0.18, 0.8, '#F9D64A'),
             prostokat(9.7, 3.35, 1.1, 0.18, '#F9D64A'))
]

for i in range(min(num_presents, len(presents_list))):
    presents_list[i]()

# NAPIS
ax.text(6, 0.55, 'WESOŁYCH ŚWIĄT!',
        fontsize=25, color='#FFD95A',
        weight='bold', ha='center',
        family='serif')

ax.axis('off')
plt.tight_layout()

# Wyświetlenie rysunku w Streamlit
st.pyplot(fig)
