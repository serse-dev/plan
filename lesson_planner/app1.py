import streamlit as st

# Энгийн загварчлал (AI ашиглахгүй)
def simple_lesson_planner(topic, grade, duration):
    return f"""
{topic} хичээлийн төлөвлөгөө ({duration} минут):
1. Зорилго: Сэдвийн үндсийг ойлгох
2. Үе шат:
   - 10 мин: Танилцуулга
   - {duration-20} мин: Үндсэн хэсэг
   - 10 мин: Дүгнэлт
3. Гэрийн даалгавар: Сэдвийг давтах"""

st.title("Энгийн Lesson Planner")
topic = st.text_input("Сэдэв:")
plan = simple_lesson_planner(topic, "6-8", 45)
st.text_area("Төлөвлөгөө:", plan)