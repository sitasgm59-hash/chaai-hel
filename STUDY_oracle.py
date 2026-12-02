import streamlit as st
st.title("Chaai Hel 🍵")
a, b, c = st.tabs(["چای خوونه " , "برنامز", "پشتِ پرده"])
with a: 
  st.write("اومدی؟ چه خوب... چای هنوز گرمه.🍂")
  name = st.text_input("دوست داری چی صدات کنم؟")
  if st.button("اینجوری راحتم^^"):
   if name:
    st.write("خیلی خوش اومدی به پلنر ازمایشی من^^", name )
  hours = st.number_input("امروز چند ساعت پای رویاهات نشستی؟", max_value=20 , min_value= 0, step=1)
  mins = st.number_input("دقیقه", min_value=0, max_value=59 , step=1)
  overall= (hours*60) + mins
  if st.button("نتیجه ام رو بگو'-' "):
    if overall>= 360:
     st.write("می‌دونستم از پسش برمیای🌱")
    elif overall >= 180: 
     st.write("آروم‌آروم داری راه می‌افتی.✨")
    else:
     st.write("حیفه امروز بیشتر از این تلاش نکنی🕯️")

with b:
  st.write("باید حواست به چالشایی که میذاری باشه مگه نه؟")
  challenge_name = st.text_input("چه چالشی رو می خوای شروع بکنی؟")
  challenge_days = st.number_input("چند روز می خوای ادامش بدی؟", min_value=3)
  challenge_level = st.radio("چقدر بهت سخت بگیرم'-'؟",["تا می تونی سخت بگیر⟁", "حالا خیلیم سخت نگیر◇","این سری رو راحت بگیر⌄"])
  if  challenge_level == "تا می تونی سخت بگیر⟁":
   freezes = 0
  elif challenge_level ==  "حالا خیلیم سخت نگیر◇":
   freezes =1
  else:
   freezes =2
   
  if st.button("دان:) "):
  
  
   

   if freezes>1:
    st.write("زندگی همیشه طبق برنامه پیش نمی‌ره، نه؟ دو روز فرصت داری که از مسیرت جا بمونی.")
   elif freezes>0 :
     st.write("گاهی آدم خسته می‌شه... یه روز فرصت داری که به خودت استراحت بدی.")
   else:
    st.write("این بار دیگه شوخی نداریم! حتی یه روز جا بمونی، چالشت تموم می‌شه.")
 
   st.write(freezes)
  
with c:
  st.write("چه خبرا؟!")