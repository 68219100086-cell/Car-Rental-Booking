import streamlit as st
from datetime import date

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Car Rental Booking",
    page_icon="🚗",
    layout="wide"
)

# กำหนดราคารถ
prices = {
    "รถเก๋ง": 800,
    "รถ SUV": 1200,
    "รถกระบะ": 1000
}

# หัวข้อเว็บไซต์
st.title("🚗 Car Rental Booking")
st.write("ระบบจองรถเช่า")
st.divider()

# แสดงประเภทรถ
st.subheader("ประเภทรถเช่า")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("🚘 รถเก๋ง")
    st.write("800 บาท/วัน")

with col2:
    st.info("🚙 รถ SUV")
    st.write("1,200 บาท/วัน")

with col3:
    st.info("🛻 รถกระบะ")
    st.write("1,000 บาท/วัน")

st.divider()

# แบบฟอร์มจองรถ
st.subheader("📝 แบบฟอร์มจองรถเช่า")

name = st.text_input("ชื่อผู้เช่า")
phone = st.text_input("เบอร์โทรศัพท์")

car = st.selectbox(
    "เลือกประเภทรถ",
    list(prices.keys())
)

start_date = st.date_input(
    "วันที่รับรถ",
    value=date.today()
)

end_date = st.date_input(
    "วันที่คืนรถ",
    value=date.today()
)

# คำนวณค่าเช่า
price = prices[car]
days = (end_date - start_date).days

if days > 0:
    total = price * days
else:
    total = 0

st.divider()

# แสดงราคา
st.subheader("💰 รายละเอียดค่าเช่า")

st.write(f"ราคาเช่าต่อวัน: {price:,} บาท")
st.write(f"จำนวนวันเช่า: {days} วัน")

if days > 0:
    st.success(f"ยอดรวม: {total:,} บาท")
else:
    st.warning("กรุณาเลือกวันที่คืนรถหลังวันที่รับรถ")

st.divider()

# ปุ่มยืนยันการจอง
if st.button("ยืนยันการจองรถ", type="primary"):

    if name.strip() == "":
        st.error("กรุณากรอกชื่อผู้เช่า")

    elif not phone.isdigit() or len(phone) != 10:
        st.error("กรุณากรอกเบอร์โทรศัพท์ 10 หลัก")

    elif days <= 0:
        st.error("กรุณาเลือกวันที่คืนรถให้ถูกต้อง")

    else:
        st.success("จองรถเช่าเรียบร้อยแล้ว!")

        st.subheader("📋 สรุปรายการจอง")

        st.write(f"ชื่อผู้เช่า: {name}")
        st.write(f"เบอร์โทรศัพท์: {phone}")
        st.write(f"ประเภทรถ: {car}")
        st.write(f"วันที่รับรถ: {start_date}")
        st.write(f"วันที่คืนรถ: {end_date}")
        st.write(f"จำนวนวัน: {days} วัน")
        st.write(f"ราคาเช่าต่อวัน: {price:,} บาท")

        st.success(f"ยอดรวมทั้งหมด {total:,} บาท")

st.divider()
st.caption("🚗 CAR RENTAL BOOKING")
