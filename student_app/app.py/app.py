
import streamlit as st
import pandas as pd

# გვერდის კონფიგურაცია
st.set_page_config(
    page_title="სტუდენტების მართვის სისტემა",
    page_icon="🎓",
    layout="wide"
)

# სტუდენტების სიის შექმნა
if "students" not in st.session_state:
    st.session_state.students = []

students = st.session_state.students

# გვერდითი მენიუ
st.sidebar.title("🎓 მენიუ")

page = st.sidebar.selectbox(
    "აირჩიე გვერდი",
    [
        "მთავარი",
        "სტუდენტის დამატება",
        "სტუდენტების სია",
        "სტატისტიკა"
    ]
)

# მონაცემების ცხრილად გარდაქმნა
df = pd.DataFrame(students)


# =========================
# მთავარი გვერდი
# =========================

if page == "მთავარი":

    st.markdown("""
    <div style="
        background: linear-gradient(135deg, #172554, #2563eb);
        padding: 35px;
        border-radius: 18px;
        color: white;
    ">
        <h1>მოგესალმები! 👋</h1>
        <h2>სტუდენტების მართვის სისტემა</h2>
        <p>მართე სტუდენტების მონაცემები მარტივად,
        სწრაფად და ეფექტურად.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if students:
        average_grade = sum(
            s["grade"] for s in students
        ) / len(students)

        best_grade = max(
            s["grade"] for s in students
        )
    else:
        average_grade = 0
        best_grade = 0

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("👥 სტუდენტები", len(students))

    with col2:
        st.metric("📊 საშუალო ქულა", f"{average_grade:.1f}")

    with col3:
        st.metric("🏆 საუკეთესო ქულა", best_grade)

    st.divider()

    st.subheader("სისტემის შესაძლებლობები")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "➕ სტუდენტის დამატება\n\n"
            "დაარეგისტრირე ახალი სტუდენტი."
        )

        st.info(
            "📋 სტუდენტების სია\n\n"
            "ნახე ყველა სტუდენტის მონაცემი."
        )

    with col2:
        st.info(
            "📊 სტატისტიკა\n\n"
            "გააანალიზე სტუდენტების შედეგები."
        )

        st.info(
            "🎓 აკადემიური პროგრესი\n\n"
            "აკონტროლე სტუდენტების შეფასებები."
        )


# =========================
# სტუდენტის დამატება
# =========================

elif page == "სტუდენტის დამატება":

    st.title("➕ სტუდენტის დამატება")

    with st.form("student_form"):

        name = st.text_input("სახელი")

        surname = st.text_input("გვარი")

        age = st.number_input(
            "ასაკი",
            min_value=10,
            max_value=100,
            step=1
        )

        city = st.selectbox(
            "აირჩიე ქალაქი",
            ["ფოთი", "ბათუმი", "თბილისი", "ქუთაისი"]
        )

        language = st.radio(
            "აირჩიე პროგრამირების ენა",
            ["Python", "Java", "JavaScript"]
        )

        grade = st.slider(
            "შეფასება",
            0,
            100,
            50
        )

        comment = st.text_area(
            "დამატებითი კომენტარი"
        )

        submit_button = st.form_submit_button("დამატება")

    if submit_button:

        if not name.strip() or not surname.strip():

            st.error("გთხოვ, შეიყვანე სახელი და გვარი!")

        elif age < 10 or age > 100:

            st.error("ასაკი უნდა იყოს 10-დან 100 წლამდე!")

        elif grade < 0 or grade > 100:

            st.error("შეფასება უნდა იყოს 0-დან 100-მდე!")

        else:

            student = {
                "name": name.strip(),
                "surname": surname.strip(),
                "age": age,
                "city": city,
                "language": language,
                "grade": grade,
                "comment": comment
            }

            st.session_state.students.append(student)

            st.success(
                f"სტუდენტი {name} {surname} დამატებულია!"
            )


# =========================
# სტუდენტების სია
# =========================

elif page == "სტუდენტების სია":

    st.title("📋 სტუდენტების სია")

    if students:

        city_filter = st.selectbox(
            "გაფილტრე ქალაქის მიხედვით",
            ["ყველა"] + sorted(
                set(s["city"] for s in students)
            )
        )

        if city_filter == "ყველა":

            filtered_students = students

        else:

            filtered_students = [
                student
                for student in students
                if student["city"] == city_filter
            ]

        st.subheader("სტუდენტების ცხრილი")

        st.dataframe(
            filtered_students,
            use_container_width=True
        )

        st.subheader("სტუდენტების დეტალები")

        for student in filtered_students:

            with st.expander(
                f"{student['name']} {student['surname']}"
            ):

                st.write(f"ასაკი: {student['age']}")

                st.write(f"ქალაქი: {student['city']}")

                st.write(
                    f"პროგრამირების ენა: {student['language']}"
                )

                st.write(f"შეფასება: {student['grade']}")

                st.write(f"კომენტარი: {student['comment']}")

    else:

        st.info("სტუდენტები ჯერ არ არის დამატებული.")


# =========================
# სტატისტიკა
# =========================

elif page == "სტატისტიკა":

    st.title("📊 სტუდენტების სტატისტიკა")

    if students:

        average_grade = sum(
            s["grade"] for s in students
        ) / len(students)

        max_grade = max(
            s["grade"] for s in students
        )

        min_grade = min(
            s["grade"] for s in students
        )

        excellent_students = sum(
            1 for s in students
            if s["grade"] >= 90
        )

        st.metric(
            "საშუალო შეფასება",
            f"{average_grade:.1f}"
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("მაქსიმალური ქულა", max_grade)

        with col2:
            st.metric("მინიმალური ქულა", min_grade)

        with col3:
            st.metric(
                "90 ან მეტი ქულის მქონე სტუდენტები",
                excellent_students
            )

        # დიაგრამებისთვის მონაცემების მომზადება
        chart_data = pd.DataFrame({
            "სტუდენტი": [
                s["name"] + " " + s["surname"]
                for s in students
            ],
            "შეფასება": [
                s["grade"] for s in students
            ]
        })

        st.subheader("📈 შეფასებების ხაზოვანი დიაგრამა")

        st.line_chart(
            chart_data.set_index("სტუდენტი")
        )

        st.subheader("📊 შეფასებების სვეტოვანი დიაგრამა")

        st.bar_chart(
            chart_data.set_index("სტუდენტი")
        )

    else:

        st.info(
            "სტატისტიკის სანახავად ჯერ დაამატე სტუდენტები."
        )
