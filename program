%%writefile app.py
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random
import numpy as np

# ==========================================
# 1. KONFIGURACJA STRONY
# ==========================================
st.set_page_config(
    page_title="Magiczna Kartka Świąteczna",
    page_icon="🎅",
    layout="centered"
)

st.title("🎄 Spersonalizowana Kartka Świąteczna")
st.markdown("Dostosuj swoją kartkę i wyślij ją najbliższym! ❄️")

# ==========================================
# 2. PANEL KONTROLNY (SIDEBAR)
# ==========================================
st.sidebar.header("🎁 Opcje personalizacji")

imie = st.sidebar.text_input("Twoje imię:", placeholder="Wpisz imię...")

kolor_tla = st.sidebar.color_picker("🌌 Kolor nieba:", value="#10243A")

# Dynamiczny wybór koloru skóry
kolor_skory = st.sidebar.color_picker("🎅 Kolor skóry Mikołaja:", value="#F4BE91")

# Suwak do kontrolowania liczby płatków śniegu
liczba_sniegu = st.sidebar.slider(
    "❄️ Liczba płatków śniegu:",
    min_value=10,
    max_value=300,
    value=160,
    step=10
)

# Wybór liczby widocznych prezentów przy worku (od 1 do 3)
liczba_prezentow = st.sidebar.slider(
    "🎁 Liczba prezentów przy worku:",
    min_value=1,
    max_value=3,
    value=3
)

# ==========================================
# 3. PERSONALIZOWANE ŻYCZENIA
# ==========================================
if imie.strip():
    st.markdown(f"### 🎅 Wesołych Świąt, {imie.strip()}! ❤️")
    st.markdown(
        "Niech magia Świąt Bożego Narodzenia przyniesie Ci mnóstwo radości, "
        "miłości i spokoju. Niech każdy dzień będzie pełen uśmiechu! ✨"
    )
else:
    st.info("Wpisz swoje imię w panelu bocznym, aby spersonalizować życzenia. ✨")

# ==========================================
# 4. FUNKCJA GENERUJĄCA OBRAZ
# ==========================================
def rysuj_swieta(kolor_tla, kolor_skory, liczba_sniegu, liczba_prezentow):
    random.seed(15)
    
    fig, ax = plt.subplots(figsize=(11, 12))
    fig.patch.set_facecolor(kolor_tla)
    ax.set_facecolor(kolor_tla)
    
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 110)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Paleta kolorów
    red = '#C9182B'
    dark_red = '#8E1020'
    white = '#FFF9ED'
    gold = '#FFD166'
    black = '#24212A'
    
    def circle(x, y, r, color, edge=None, lw=1, z=3):
        p = patches.Circle((x, y), r, facecolor=color, edgecolor=edge if edge else color, linewidth=lw, zorder=z)
        ax.add_patch(p)

    def ellipse(x, y, w, h, color, angle=0, z=3):
        p = patches.Ellipse((x, y), w, h, angle=angle, facecolor=color, edgecolor='none', zorder=z)
        ax.add_patch(p)

    def rect(x, y, w, h, color, edge=None, radius=0, z=3):
        if radius > 0:
            p = patches.FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={radius}", facecolor=color, edgecolor=edge if edge else color, linewidth=1.5, zorder=z)
        else:
            p = patches.Rectangle((x, y), w, h, facecolor=color, edgecolor=edge if edge else color, linewidth=1, zorder=z)
        ax.add_patch(p)

    def polygon(points, color, edge=None, lw=1, z=3):
        p = patches.Polygon(points, closed=True, facecolor=color, edgecolor=edge if edge else color, linewidth=lw, joinstyle='round', zorder=z)
        ax.add_patch(p)

    def star(x, y, size, color):
        points = []
        for i in range(10):
            angle = np.pi / 2 + i * np.pi / 5
            r = size if i % 2 == 0 else size * 0.42
            points.append((x + r * np.cos(angle), y + r * np.sin(angle)))
        polygon(points, color, z=2)

    # Księżyc i gwiazdy
    circle(82, 91, 6, '#FFE8A3', z=1)
    circle(85, 94, 6, kolor_tla, z=2)

    for i in range(45):
        x = random.uniform(2, 98)
        y = random.uniform(55, 106)
        star(x, y, random.uniform(0.3, 0.9), gold)

    # Śnieg
    for i in range(liczba_sniegu):
        x = random.uniform(1, 99)
        y = random.uniform(5, 107)
        r = random.uniform(0.12, 0.42)
        circle(x, y, r, white, z=2)

    # Choinki
    def christmas_tree(x, y, size):
        rect(x - size*0.07, y, size*0.14, size*0.4, '#75452B', z=2)
        for j in range(3):
            level = y + size*0.2 + j*size*0.27
            width = size*(0.8-j*0.16)
            polygon([(x-width/2, level), (x+width/2, level), (x, level+size*0.5)], ['#145A38', '#187747', '#21965A'][j], z=2)
        for i in range(9):
            bx = x + random.uniform(-size*0.32, size*0.32)
            by = y + random.uniform(size*0.3, size*1.1)
            circle(bx, by, size*0.025, random.choice([red, gold, '#55C9FF']), z=3)
        star(x, y+size*1.27, size*0.12, gold)

    christmas_tree(8, 9, 17)
    christmas_tree(92, 10, 17)
    christmas_tree(20, 10, 11)
    christmas_tree(80, 10, 11)

    ellipse(50, 3, 120, 12, '#EAF5FF', z=3)

    # Worek prezentów
    ellipse(77, 36, 25, 35, '#96542F', z=4)
    ellipse(77, 35, 21, 31, '#B36A39', z=5)
    for x in [70, 74, 80, 84]:
        ellipse(x, 34, 1.1, 19, '#8D492A', z=6)
    ellipse(77, 51, 17, 7, '#7E3F27', z=6)
    rect(69, 51, 16, 3, gold, radius=1, z=7)
    circle(77, 54, 2, red, z=8)
    ellipse(74, 55, 6, 3, red, angle=30, z=8)
    ellipse(80, 55, 6, 3, red, angle=-30, z=8)

    # PREZENTY (dynamiczne dodawanie w zależności od suwaka)
    if liczba_prezentow >= 1:
        # Czerwony prezent
        rect(66, 26, 9, 9, '#E83C4B', radius=1, z=7)
        rect(67, 26, 2, 9, gold, z=8)
        rect(66, 29, 9, 1.5, gold, z=8)
    if liczba_prezentow >= 2:
        # Niebieski prezent
        rect(78, 29, 9, 10, '#317CC2', radius=1, z=7)
        rect(81, 29, 2, 10, gold, z=8)
    if liczba_prezentow >= 3:
        # Zielony prezent
        rect(73, 19, 9, 8, '#29996A', radius=1, z=7)
        rect(76, 19, 2, 8, gold, z=8)

    # Nogi i buty Mikołaja
    rect(37, 13, 10, 20, dark_red, radius=3, z=5)
    rect(53, 13, 10, 20, dark_red, radius=3, z=5)
    rect(37, 13, 10, 4, white, radius=1, z=6)
    rect(53, 13, 10, 4, white, radius=1, z=6)
    ellipse(40, 10, 17, 9, '#25232B', z=7)
    ellipse(59, 10, 17, 9, '#25232B', z=7)
    ellipse(39, 12, 8, 3, '#45414B', z=8)
    ellipse(58, 12, 8, 3, '#45414B', z=8)

    # Tułów (Kostium)
    polygon([(34, 32), (66, 32), (72, 65), (28, 65)], red, '#780D1C', 2, z=5)
    polygon([(28, 65), (38, 65), (40, 33), (34, 32)], dark_red, z=6)
    ellipse(50, 63, 24, 8, white, z=7)
    rect(47.5, 35, 5, 29, white, radius=1, z=7)
    for y in [39, 46, 53, 59]:
        circle(50, y, 1.1, gold, edge='#B17A25', lw=0.7, z=8)
    rect(34, 43, 32, 4, '#28232A', radius=1, z=8)
    rect(46, 42, 8, 6, gold, edge='#B17A25', radius=1, z=9)
    rect(48, 43, 4, 4, '#28232A', radius=0.5, z=10)

    # Ręce
    polygon([(34, 62), (27, 61), (17, 43), (24, 39), (39, 53)], red, '#780D1C', 2, z=6)
    polygon([(66, 62), (73, 60), (78, 44), (72, 40), (61, 53)], red, '#780D1C', 2, z=6)
    ellipse(22, 41, 9, 6, white, angle=-55, z=7)
    ellipse(75, 43, 9, 6, white, angle=55, z=7)
    circle(19, 36, 4, kolor_skory, z=8)  # Wykorzystanie parametru
    circle(78, 38, 4, kolor_skory, z=8)  # Wykorzystanie parametru

    # Głowa, szyja, uszy
    rect(45, 62, 10, 9, kolor_skory, radius=2, z=7)
    circle(36, 76, 4, kolor_skory, z=8)
    circle(64, 76, 4, kolor_skory, z=8)
    circle(50, 77, 15, kolor_skory, edge='#B87957', lw=1.5, z=9)

    circle(40, 73, 3, '#ED8B7C', z=10)
    circle(60, 73, 3, '#ED8B7C', z=10)
    ellipse(44, 80, 3, 4, white, z=11)
    ellipse(56, 80, 3, 4, white, z=11)
    circle(44.5, 80, 1.2, black, z=12)
    circle(56.5, 80, 1.2, black, z=12)
    circle(44.8, 80.5, 0.4, white, z=13)
    circle(56.8, 80.5, 0.4, white, z=13)
    ellipse(44, 83, 5, 1.5, white, angle=10, z=12)
    ellipse(56, 83, 5, 1.5, white, angle=-10, z=12)
    circle(50, 75, 2.7, '#E77E6D', z=13)
    circle(50.8, 76, 0.6, '#FFC0AC', z=14)

    # Broda
    ellipse(50, 64, 26, 19, white, z=12)
    polygon([(38, 68), (42, 58), (50, 51), (58, 58), (62, 68), (57, 64), (53, 58), (50, 55), (47, 58), (43, 64)], white, '#D8D8D8', 1, z=13)
    for x, y, r in [(39, 66, 4), (43, 61, 4), (47, 59, 3.5), (53, 59, 3.5), (57, 61, 4), (61, 66, 4), (46, 55, 3), (54, 55, 3), (50, 53, 3)]:
        circle(x, y, r, white, z=14)
    ellipse(45, 70, 9, 5, white, angle=20, z=15)
    ellipse(55, 70, 9, 5, white, angle=-20, z=15)

    smile = patches.Arc((50, 72), 6, 3, theta1=200, theta2=340, color='#713D35', linewidth=1.5, zorder=16)
    ax.add_patch(smile)

    # Czapka
    polygon([(36, 87), (40, 99), (53, 104), (63, 88)], red, '#850F20', 2, z=16)
    polygon([(40, 99), (53, 104), (54, 89), (43, 88)], '#A91225', z=17)
    ellipse(50, 87, 30, 7, white, z=18)
    circle(53, 104, 4.5, white, edge='#E0DFDA', lw=1, z=19)
    circle(52, 105, 1, '#FFFFFF', z=20)

    # Napisy
    ax.text(50, 108, 'WESOŁYCH ŚWIĄT!', ha='center', va='center', fontsize=19, fontweight='bold', color=gold, family='serif', zorder=25)
    ax.text(50, 5, 'Merry Christmas', ha='center', fontsize=12, color='#3977A6', style='italic', zorder=20)

    # Dodatkowe gwiazdki/śnieżynki
    for i in range(18):
        x = random.uniform(2, 98)
        y = random.uniform(15, 105)
        if i % 2 == 0:
            ax.text(x, y, '*', color=white, fontsize=random.randint(10, 18), ha='center', zorder=22)
        else:
            circle(x, y, 0.6, '#A9E5FF', z=22)

    plt.tight_layout()
    return fig

# Wygenerowanie i pokazanie obrazka w Streamlit
fig = rysuj_swieta(kolor_tla, kolor_skory, liczba_sniegu, liczba_prezentow)
st.pyplot(fig)
plt.close(fig)

# Stopka
st.markdown("---")
st.markdown(
    """
    <div style="text-align:center;">
        <h3>❄️ Wesołych Świąt! 🎄</h3>
        <p>Aplikacja stworzona przy użyciu biblioteki Streamlit i Matplotlib</p>
    </div>
    """,
    unsafe_allow_html=True
)
