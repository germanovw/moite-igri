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
    "https://store-images.s-microsoft.com/image/apps.17382.13510798885735219.9735d495-578c-4a4c-b892-3eb3a780b3a0.d3792486-cf98-40c0-a2c1-d6443f0e2b70?q=90&w=177&h=265",
    "https://upload.wikimedia.org/wikipedia/en/a/a5/Grand_Theft_Auto_V.png?utm_source=en.wikipedia.org&utm_campaign=index&utm_content=original",
    "https://cms-assets.unrealengine.com/cmkr1i7c9047e07n0es5291ez/output=format:webp/cmdsorckzwlpm07o7hww4n9p2",
    "https://img.redbull.com/images/c_crop,x_0,y_0,h_864,w_1920/c_fill,w_1700,h_765/q_auto,f_webp/redbullcom/2018/02/09/cac01493-b2c5-4a60-a913-42cb7720c503/fortnite-dropzone",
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
