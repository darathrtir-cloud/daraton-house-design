import streamlit as st
import random
import time

# --- ตั้งค่าหน้าจอ ---
st.set_page_config(page_title="My Sweet Home", layout="wide")

# ตกแต่งสีพื้นหลังแบบพาสเทล
st.markdown("""
    <style>
    .stApp { background-color: #fff5f7; }
    h1 { color: #ff8da1; font-family: 'Tahoma'; text-align: center; }
    .stButton>button { background-color: #ffb6c1; color: white; border-radius: 15px; border: none; }
    </style>
    """, unsafe_allow_html=True)

st.title("🏡 My Lovely House Maker: สร้างบ้านในฝัน ✨")
st.write("<p style='text-align: center;'>มาออกแบบบ้านที่อบอุ่นและคาวาอี้ที่สุดในโลกกันเถอะ!</p>", unsafe_allow_html=True)
st.divider()

# --- ลิงก์รูปภาพชุดใหม่ (มินิมอล & น่ารักชัวร์) ---
# ผมใช้รูปจาก Unsplash ที่เลือกมาแล้วว่าโหลดไวและสวยครับ
house_list = {
    "Cozy Minimalist (ขาว-ไม้)": "https://images.unsplash.com/photo-1583608205776-bfd35f0d9f83?w=800&q=80",
    "Nordic Sweet (พาสเทล)": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=800&q=80",
    "Japanese Zen (เรียบง่าย)": "https://images.unsplash.com/photo-1505691938895-1758d7eaa511?w=800&q=80",
    "Tiny House (บ้านจิ๋ว)": "https://images.unsplash.com/photo-1510798831971-661eb04b3739?w=800&q=80"
}

# --- เมนูข้างๆ (Sidebar) ---
with st.sidebar:
    st.header("🎀 ตกแต่งบ้าน")
    style = st.selectbox("เลือกแบบที่ชอบ", list(house_list.keys()))
    material = st.radio("เลือกวัสดุหลัก", ["ไม้โทนอุ่น", "ปูนสีครีม", "อิฐขาว"])
    budget = st.slider("งบประมาณ (บาท)", 500000, 3000000, 1000000, step=50000)
    
    st.write("---")
    st.write("**ตัวอย่างสไตล์ที่เลือก:**")
    # แสดงรูปเล็กใน sidebar เพื่อเช็คว่าโหลดขึ้นไหม
    st.image(house_list[style], use_container_width=True)

# --- หน้าจอหลัก ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🏘️ รูปแบบบ้าน")
    # แสดงรูปใหญ่
    st.image(house_list[style], use_container_width=True, caption=f"สไตล์ {style}")
    st.info(f"คุณเลือกแบบ: {style} \nวัสดุ: {material}")

with col2:
    if st.button("✨ กดเพื่อประเมินราคาสร้าง"):
        with st.spinner("รอสักครู่... กำลังคำนวณให้นะคะ"):
            time.sleep(1.2)
            
            # Logic คำนวณ
            final_cost = budget * random.uniform(0.9, 1.25)
            
            st.subheader("📋 สรุปผลการประเมิน")
            if final_cost > budget:
                st.warning(f"งบอาจจะไม่พอนะคะ (ราคาประเมิน: {int(final_cost):,} บาท)")
                st.write("แนะนำ: ลองลดสเปควัสดุลงดูนะ")
            else:
                st.success(f"งบพอดีเลยค่ะ! (ราคาประเมิน: {int(final_cost):,} บาท)")
                st.write("เตรียมเริ่มสร้างได้เลย!")
            
            # กราฟสถิติแบบนักศึกษาทำเอง
            st.write("---")
            st.write("📊 คะแนนวิเคราะห์:")
            scores = {
                "ความน่ารัก": random.randint(85, 100),
                "ความแข็งแรง": random.randint(70, 95),
                "ความคุ้มค่า": random.randint(60, 90)
            }
            st.bar_chart(scores)
            st.write("💖 **คำแนะนำเพิ่มเติม:** เพิ่มหน้าต่างเยอะๆ จะช่วยให้บ้านดูโปร่งขึ้นค่ะ!")