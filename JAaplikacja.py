import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

st.set_page_config(page_title="Kreator Świętego Mikołaja", page_icon="🎅", layout="centered")

st.title("🎅 Interaktywny Kreator Świętego Mikołaja")
st.write("Dostosuj wygląd Mikołaja, jego worek, brodę oraz prezenty za pomocą panelu bocznego!")

# --- PANEL BOCZNY (KONTROLA) ---
st.sidebar.header("⚙️ Ustawienia wyglądu")

# 1. Kolor ubrania
kolor_ubrania_opcja = st.sidebar.selectbox(
    "Kolor ubrania Mikołaja",
    ["Tradycyjny czerwony", "Leśny zielony", "Mroźny niebieski", "Królewski fiolet"]
)
mapa_kolorow_ubrania = {
    "Tradycyjny czerwony": "#D32F2F",
    "Leśny zielony": "#2E7D32",
    "Mroźny niebieski": "#1565C0",
    "Królewski fiolet": "#6A1B9A"
}
kolor_ubrania = mapa_kolorow_ubrania[kolor_ubrania_opcja]

# 2. Kolor worka
kolor_worka_opcja = st.sidebar.selectbox(
    "Kolor worka",
    ["Klasyczny brązowy", "Złoty", "Szary"]
)
mapa_kolorow_worka = {
    "Klasyczny brązowy": "#8B5A2B",
    "Złoty": "#D4AF37",
    "Szary": "#708090"
}
kolor_worka = mapa_kolorow_worka[kolor_worka_opcja]

# 3. Kolor włosów i brody
kolor_brody_opcja = st.sidebar.selectbox(
    "Kolor włosów i brody",
    ["Śnieżnobiały", "Klasyczny siwy", "Złoty blond", "Ciemny brąz"]
)
mapa_kolorow_brody = {
    "Śnieżnobiały": "#F5F5F5",
    "Klasyczny siwy": "#D3D3D3",
    "Złoty blond": "#F9E79F",
    "Ciemny brąz": "#4A2E1B"
}
kolor_brody = mapa_kolorow_brody[kolor_brody_opcja]

# 4. Grzeczność (prezenty)
poziom_grzecznosci = st.sidebar.slider(
    "Jak grzeczny byłeś w tym roku? (Liczba prezentów)",
    min_value=0,
    max_value=10,
    value=3
)

# 5. Zima
zima = st.sidebar.checkbox("Włącz opady śniegu ❄️", value=True)

# --- FUNKCJA RYSOWANIA ---
def narysuj_mikolaja_streamlit(zima, kolor_ubrania, kolor_worka, kolor_brody, prezenty_ilosc):
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.set_aspect('equal')
    ax.axis('off')

    # Świąteczne tło (ciemnoniebieskie nocne niebo)
    tlo = patches.Rectangle((0, 0), 100, 100, color='#0B1D3A')
    ax.add_patch(tlo)

    # Dodanie śnieżnej ziemi (zaspy)
    ziemia = patches.Ellipse((50, -10), 150, 40, color='#EBF3FA')
    ax.add_patch(ziemia)

    # Śnieg
    if zima:
        np.random.seed(42)
        for _ in range(90):
            x_snieg = np.random.uniform(0, 100)
            y_snieg = np.random.uniform(15, 100)
            rozmiar = np.random.uniform(0.5, 1.8)
            platki = patches.Circle((x_snieg, y_snieg), rozmiar, color='white', alpha=0.8)
            ax.add_patch(platki)

    dy = -6  # Przesunięcie pionowe postaci do ziemi

    # ================= MIKOŁAJ =================
    # Worek z prezentami
    worek_glowny = patches.Ellipse((25, 35 + dy), 24, 30, angle=-15, color=kolor_worka)
    ax.add_patch(worek_glowny)
    worek_gora = patches.Ellipse((31, 46 + dy), 10, 10, color=kolor_worka)
    ax.add_patch(worek_gora)
    wstazka = patches.Ellipse((30, 43 + dy), 8, 3, angle=-15, color='red')
    ax.add_patch(wstazka)

    # Nogi Mikołaja
    lewa_nogawka = patches.Rectangle((41, 17 + dy), 5, 6, color=kolor_ubrania)
    prawa_nogawka = patches.Rectangle((54, 17 + dy), 5, 6, color=kolor_ubrania)
    ax.add_patch(lewa_nogawka)
    ax.add_patch(prawa_nogawka)

    lewy_but = patches.Ellipse((43.5, 16 + dy), 8, 4, color='#1A1A1A')
    prawy_but = patches.Ellipse((56.5, 16 + dy), 8, 4, color='#1A1A1A')
    ax.add_patch(lewy_but)
    ax.add_patch(prawy_but)

    # Czerwony strój Mikołaja - brzuch
    brzuch = patches.Circle((50, 38 + dy), 18, color=kolor_ubrania)
    ax.add_patch(brzuch)

    # DETALE STROJU:
    pionowy_pas = patches.Rectangle((48.5, 26 + dy), 3, 28, color='white')
    ax.add_patch(pionowy_pas)

    # Złote guziki
    guziki_y = [33.5 + dy, 38.0 + dy, 42.5 + dy, 47.0 + dy, 51.5 + dy]
    for gy in guziki_y:
        guzik = patches.Circle((50, gy), 0.9, color='#FFD700')
        ax.add_patch(guzik)

    # Pas Mikołaja
    pas = patches.Rectangle((34.2, 26 + dy), 31.6, 4, color='black')
    ax.add_patch(pas)
    klamra = patches.Rectangle((47.5, 25.75 + dy), 5, 4.5, edgecolor='#FFD700', facecolor='none', linewidth=3)
    ax.add_patch(klamra)

    # Ręce
    lewa_reka = patches.Ellipse((34, 36 + dy), 12, 6, angle=-135, color=kolor_ubrania)
    prawa_reka = patches.Ellipse((66, 36 + dy), 12, 6, angle=135, color=kolor_ubrania)
    ax.add_patch(lewa_reka)
    ax.add_patch(prawa_reka)

    lewy_mankiet = patches.Ellipse((31, 33 + dy), 4.5, 2.5, angle=-135, color='white')
    prawy_mankiet = patches.Ellipse((69, 33 + dy), 4.5, 2.5, angle=135, color='white')
    ax.add_patch(lewy_mankiet)
    ax.add_patch(prawy_mankiet)

    lewa_rekawica = patches.Circle((29.5, 31.5 + dy), 3.5, color='#2F4F4F')
    prawa_rekawica = patches.Circle((70.5, 31.5 + dy), 3.5, color='#2F4F4F')
    ax.add_patch(lewa_rekawica)
    ax.add_patch(prawa_rekawica)

    # Twarz
    twarz = patches.Circle((50, 61 + dy), 8, color='#FFD1A9')
    ax.add_patch(twarz)

    # Oczy, nos, rumieńce
    lewe_oko = patches.Circle((47, 63 + dy), 1, color='#1A1A1A')
    prawe_oko = patches.Circle((53, 63 + dy), 1, color='#1A1A1A')
    ax.add_patch(lewe_oko)
    ax.add_patch(prawe_oko)

    nos = patches.Circle((50, 60 + dy), 1.5, color='#E57373')
    ax.add_patch(nos)

    lewy_rumieniec = patches.Circle((44, 59.5 + dy), 1.5, color='#FF8A80', alpha=0.6)
    prawy_rumieniec = patches.Circle((56, 59.5 + dy), 1.5, color='#FF8A80', alpha=0.6)
    ax.add_patch(lewy_rumieniec)
    ax.add_patch(prawy_rumieniec)

    # Broda
    broda_trojkat = patches.Polygon([[43.5, 56.5 + dy], [56.5, 56.5 + dy], [50, 46.5 + dy]], color=kolor_brody)
    ax.add_patch(broda_trojkat)

    # Usta
    usta = patches.Arc((50, 56.5 + dy), 4, 3, angle=0, theta1=180, theta2=360, color='black', linewidth=3)
    ax.add_patch(usta)

    # Czapka (kolor czapki powiązany z kolorem ubrania, pompon/futerko z kolorem brody dla spójności)
    czapka_trojkat = patches.Polygon([[41, 66 + dy], [59, 66 + dy], [50, 82 + dy]], color=kolor_ubrania)
    ax.add_patch(czapka_trojkat)
    futerko = patches.Ellipse((50, 66.5 + dy), 18, 3.5, color=kolor_brody)
    ax.add_patch(futerko)
    pompon = patches.Circle((50, 82.5 + dy), 2.5, color=kolor_brody)
    ax.add_patch(pompon)

    # ================= PREZENTY (UZALEŻNIONE OD GRZECZNOŚCI) =================
    kolory_prezentow = ['#FF1744', '#00E676', '#2979FF', '#FFEA00', '#AA00FF']
    np.random.seed(10)  # Stałe pozycje prezentów
    for i in range(prezenty_ilosc):
        # Generowanie losowych małych prezentów rozrzuconych wokół worka i nóg
        px = np.random.uniform(12, 38)
        py = np.random.uniform(10, 20)
        szer = np.random.uniform(3, 5)
        wys = np.random.uniform(3, 5)
        kolor_p = kolory_prezentow[i % len(kolory_prezentow)]
        
        # Pudełko
        ax.add_patch(patches.Rectangle((px, py), szer, wys, color=kolor_p))
        # Wstążka pozioma i pionowa
        ax.add_patch(patches.Rectangle((px, py + wys/2 - 0.3), szer, 0.6, color='gold'))
        ax.add_patch(patches.Rectangle((px + szer/2 - 0.3, py), 0.6, wys, color='gold'))

    # ================= RENIFER (RUDOLF) =================
    rx, ry = 78, 25 + dy
    nogi_kolor = '#5C4033'
    ax.add_patch(patches.Rectangle((rx - 6, ry - 10), 2.5, 11, color=nogi_kolor))
    ax.add_patch(patches.Rectangle((rx + 2, ry - 10), 2.5, 11, color=nogi_kolor))
    ax.add_patch(patches.Ellipse((rx - 4.75, ry - 10), 3.5, 2, color='#1A1A1A'))
    ax.add_patch(patches.Ellipse((rx + 3.25, ry - 10), 3.5, 2, color='#1A1A1A'))

    tulow = patches.Ellipse((rx, ry), 18, 12, angle=10, color='#8B5A2B')
    ax.add_patch(tulow)

    szyja = patches.Ellipse((rx + 5, ry + 7), 6, 12, angle=-30, color='#8B5A2B')
    ax.add_patch(szyja)

    glowa_renea = patches.Ellipse((rx + 9, ry + 14), 10, 7, angle=20, color='#8B5A2B')
    ax.add_patch(glowa_renea)

    ucho = patches.Ellipse((rx + 5, ry + 17), 2, 4, angle=30, color='#8B5A2B')
    ax.add_patch(ucho)

    oko_renea = patches.Circle((rx + 8, ry + 15), 0.8, color='#1A1A1A')
    ax.add_patch(oko_renea)

    czerwony_nos = patches.Circle((rx + 14.5, ry + 15), 1.8, color='red')
    ax.add_patch(czerwony_nos)

    ax.plot([rx + 6, rx + 4], [ry + 17, ry + 23], color='#5C4033', linewidth=3)
    ax.plot([rx + 5, rx + 2], [ry + 20, ry + 21], color='#5C4033', linewidth=2)
    ax.plot([rx + 4.5, rx + 3], [ry + 21.5, ry + 23], color='#5C4033', linewidth=2)

    plt.title("Wesołych Świąt!", fontsize=20, color='white', weight='bold', pad=-40, fontname='DejaVu Sans')
    return fig

# Generowanie i renderowanie wykresu w Streamlit
fig = narysuj_mikolaja_streamlit(zima, kolor_ubrania, kolor_worka, kolor_brody, poziom_grzecznosci)
st.pyplot(fig)
