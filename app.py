import streamlit as st

st.title("Моята колекция от игри")

# Масиви само с информация за Minecraft
games = ["Minecraft"]
genres = ["Приключенска"]
images = ["https://www.theguardian.com/technology/2014/sep/15/minecraft-mojang-microsoft#img-1"]

# Извеждане на информацията
for i in range(len(games)):
    st.subheader(games[i])
    st.write("Жанр:", genres[i])
    st.image(images[i], width=300)
    st.divider()
