import streamlit as st

st.header("🎮 Моите любими игри")

# Масиви с информация за новите игри
games = [
    "Minecraft",
    "GTA V",
    "Rocket League",
    "Fortnite",
    "Chess"
]

genres = [
    "Приключенска",
    "Екшън",
    "Спортна / Състезателна",
    "Батъл роял",
    "Стратегия / Настолна"
]

images = [
    "https://www.theguardian.com/technology/2014/sep/15/minecraft-mojang-microsoft#img-1",
    "https://upload.wikimedia.org/wikipedia/en/a/a5/Grand_Theft_Auto_V.png?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=original",
    "https://cms-assets.unrealengine.com/cmkr1i7c9047e07n0es5291ez/output=format:webp/cmdsorckzwlpm07o7hww4n9p2",
    "https://www.imdb.com/title/tt8020008/mediaviewer/rm528867841/?ref_=tt_ov_i",
    "https://upload.wikimedia.org/wikipedia/commons/6/6f/ChessSet.jpg?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=original"
]

# Създаване на две колони за по-красив изглед
col1, col2 = st.columns(2)

for i in range(len(games)):
    if i % 2 == 0:
        with col1:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.divider()
    else:
        with col2:
            st.subheader(games[i])
            st.write("Жанр:", genres[i])
            st.image(images[i], width=250)
            st.divider()
