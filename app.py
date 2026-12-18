import streamlit as st

st.set_page_config(page_title="MafuthaFashion Shop 👑", page_icon="👑", layout="wide")

# --- WHATSAPP ---
WHATSAPP_NUMBER = "27761156354"
WHATSAPP_LINK = f"https://wa.me/{WHATSAPP_NUMBER}?text=Hi%20MafuthaFashion!%20I%20want%20help%20with%20size%20/%20order%20please!"

# --- STYLE - BIG + ATTRACTIVE ---
st.markdown("""
<style>
    .main { background: #fff0f5; }
    .hero { background: linear-gradient(135deg, #000000 0%, #ff0066 50%, #ffcc00 100%); padding: 35px; border-radius: 25px; text-align: center; color: white; }
    .hero h1 { color: white; font-size: 50px; margin: 0; text-shadow: 2px 2px 4px black; }
    .hero h2 { color: #ffcc00; font-size: 26px; margin: 5px; }
    .big-card { background: white; padding: 22px; border-radius: 25px; border: 3px solid #ff0066; box-shadow: 0 8px 20px rgba(255,0,102,0.2); margin-bottom: 18px; text-align: center; }
    .big-emoji { font-size: 80px; }
    .big-price { color: #ff0066; font-size: 32px; font-weight: bold; }
    .old-price { color: grey; font-size: 18px; text-decoration: line-through; }
    .save-badge { background: #ff0066; color: white; padding: 6px 14px; border-radius: 30px; font-size: 14px; font-weight: bold; }
    .hot-badge { background: #ffcc00; color: black; padding: 6px 14px; border-radius: 30px; font-size: 14px; font-weight: bold; }
    .why-box { background: #e8ffe8; padding: 15px; border-radius: 15px; border: 2px solid #25D366; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>👑 MafuthaFashion Shop 👑</h1>
    <h2>🔥 MEGA SALE - UP TO 70% OFF! 🔥</h2>
    <p style="font-size:20px;">LOOK GOOD • FEEL CONFIDENT • BE YOU ✨</p>
    <p style="font-size:18px;">I Picked The BEST 14 Categories For YOU!</p>
    <p style="background:white; color:black; display:inline-block; padding:10px 20px; border-radius:30px; font-weight:bold;">💬 Need Help With Size? WhatsApp Me - I Reply!</p>
</div>
""", unsafe_allow_html=True)
st.write("")

st.link_button("💬 WHATSAPP ME - 076 115 6354 - Ask For Size / Help! (I Reply Fast!)", WHATSAPP_LINK, use_container_width=True)
st.write("")

st.markdown("""
<div class="why-box">
    <h3>🤔 Why Buy From MafuthaFashion & Not Straight To Temu?</h3>
    <p><b>1. 👑 I Picked For YOU:</b> Temu has 100M products - Confusing! I picked only BEST 14 for SA!</p>
    <p><b>2. 🇿🇦 SA Size Help:</b> Temu sizes are small! WhatsApp me - I tell you "Order 1 size up!"</p>
    <p><b>3. 💃 Full Outfits:</b> I make combos - Hoodie + Pants + Hat = Full Look!</p>
    <p><b>4. 📱 Real Person:</b> Temu = Robot. Me = Sbusiso from Makhado - I reply on WhatsApp!</p>
</div>
""", unsafe_allow_html=True)
st.write("")

c1,c2,c3,c4 = st.columns(4)
c1.metric("👗 Categories", "14")
c2.metric("⭐ Rating", "4.9/5")
c3.metric("🚚 Delivery", "2-4 Days")
c4.metric("💬 WhatsApp", "Fast Reply")

# --- YOUR 14 LINKS - EXACTLY AS YOU GAVE ME! ---
categories = [
    {"name": "1. Women's Jewelry - Earrings, Necklaces", "price": 99, "old": 299, "emoji": "💎", "tag": "🔥 BEST SELLER", "why": "Earrings under R99 - For Church + Party!", "link": "https://www.temu.com/za/womens-jewelry-o3-426.html"},
    {"name": "2. Women's Dresses - Summer + Party", "price": 149, "old": 450, "emoji": "👗", "tag": "✨ TRENDING", "why": "Dresses for SA Summer - Light, not too thick!", "link": "https://www.temu.com/za/womens-dresses-o3-31.html"},
    {"name": "3. Home Decor - Room Makeover", "price": 129, "old": 399, "emoji": "🏠", "tag": "📱 TIKTOK VIRAL", "why": "Make your room look like TikTok room!", "link": "https://www.temu.com/za/home-decor-products-o3-751.html"},
    {"name": "4. Phone Cases - iPhone + Samsung", "price": 89, "old": 199, "emoji": "📱", "tag": "💰 UNDER R100", "why": "Cute cases - Protect your phone in style!", "link": "https://www.temu.com/za/cases-holsters-sleeves-o3-2642.html"},
    {"name": "5. Women's Sweaters - Warm + Cute", "price": 179, "old": 499, "emoji": "🧶", "tag": "❄️ WINTER READY", "why": "For Winter in Limpopo - Warm + Stylish!", "link": "https://www.temu.com/za/womens-sweaters-o3-840.html"},
    {"name": "6. Women's Coats / Jackets", "price": 249, "old": 699, "emoji": "🧥", "tag": "👑 MAFUTHA PICK", "why": "For June Cold - Still look good!", "link": "https://www.temu.com/za/womens-coats-jackets-o3-721.html"},
    {"name": "7. Women's T-Shirts - Oversized", "price": 119, "old": 299, "emoji": "👕", "tag": "🔥 AMAPIANO LOOK", "why": "Oversized Tees - Amapiano + Streetwear!", "link": "https://www.temu.com/za/womens-t-shirt-o3-1891.html"},
    {"name": "8. Bedding - Soft + Cozy", "price": 199, "old": 599, "emoji": "🛏️", "tag": "😴 SLEEP LIKE QUEEN", "why": "Soft bedding - Sleep like a Queen!", "link": "https://www.temu.com/za/bedding-o3-737.html"},
    {"name": "9. Wigs / Hair - Natural Look", "price": 299, "old": 899, "emoji": "💇‍♀️", "tag": "🇿🇦 SA FAVOURITE", "why": "Wigs that look natural - SA girls love!", "link": "https://www.temu.com/za/wigs-hair-extensions-o3-848.html"},
    {"name": "10. Women's Pants - Wide-Leg", "price": 189, "old": 599, "emoji": "👖", "tag": "✨ TRENDING", "why": "Wide-Leg Pants - No need to iron!", "link": "https://www.temu.com/za/womens-pants-o3-30.html"},
    {"name": "11. Girls Dresses - Cute + Cheap", "price": 99, "old": 299, "emoji": "👧", "tag": "💖 FOR YOUR DAUGHTER", "why": "For your daughter - Cute + Cheap!", "link": "https://www.temu.com/za/girls-dresses-o3-1084.html"},
    {"name": "12. Women's Blouses - Work + Smart", "price": 139, "old": 399, "emoji": "👚", "tag": "💼 WORK READY", "why": "For Work - Smart + Cheap!", "link": "https://www.temu.com/za/womens-blouses-shirts-o3-29.html"},
    {"name": "13. Tablet / Laptop Accessories", "price": 149, "old": 399, "emoji": "💻", "tag": "🎓 FOR STUDENTS", "why": "For Students - Cheap + Useful!", "link": "https://www.temu.com/za/tablets-laptops-accessories-o3-2872.html"},
    {"name": "14. Men's T-Shirts - Streetwear", "price": 129, "old": 299, "emoji": "👔", "tag": "🔥 FOR BOYFRIEND", "why": "For Boyfriend / Brother - Streetwear!", "link": "https://www.temu.com/za/mens-t-shirts-o3-952.html"},
]

search = st.text_input("🔍 Search MafuthaFashion... Dress? Wig? Hoodie?")
# --- COMBOS - MAFUTHA SPECIAL! ---
st.markdown("## 👑 MafuthaFashion COMBOS - Full Look, 1 Click! 👑")
st.markdown("Why buy 1 item when you can get FULL LOOK? I picked the combo for you!")

# COMBO 1
st.markdown("""
<div style="background: linear-gradient(135deg, #ff0066, #ffcc00); padding: 20px; border-radius: 25px; text-align: center; color: white;">
    <h2>🔥 COMBO 1: AMAPIANO LOOK - Only R407!</h2>
    <p style="font-size: 20px;">👕 Oversized Tee R119 + 👖 Wide-Leg Pants R189 + 🧢 Hat R99</p>
    <p>Was R507 - YOU SAVE R100!</p>
</div>
""", unsafe_allow_html=True)
c1,c2,c3 = st.columns(3)
with c1:
    st.link_button("👕 Get Tee - R119", "https://www.temu.com/za/womens-t-shirt-o3-1891.html", use_container_width=True)
with c2:
    st.link_button("👖 Get Pants - R189", "https://www.temu.com/za/womens-pants-o3-30.html", use_container_width=True)
with c3:
    st.link_button("🧢 Get Hat - R99", "https://www.temu.com/za/womens-jewelry-o3-426.html", use_container_width=True)
st.write("")

# COMBO 2
st.markdown("""
<div style="background: linear-gradient(135deg, #000000, #ff0066); padding: 20px; border-radius: 25px; text-align: center; color: white;">
    <h2>⛪ COMBO 2: CHURCH LOOK - Only R387!</h2>
    <p style="font-size: 20px;">👗 Dress R149 + 💎 Earrings R99 + 👚 Blouse R139</p>
    <p>Was R487 - YOU SAVE R100!</p>
</div>
""", unsafe_allow_html=True)
c1,c2,c3 = st.columns(3)
with c1:
    st.link_button("👗 Get Dress - R149", "https://www.temu.com/za/womens-dresses-o3-31.html", use_container_width=True)
with c2:
    st.link_button("💎 Get Earrings - R99", "https://www.temu.com/za/womens-jewelry-o3-426.html", use_container_width=True)
with c3:
    st.link_button("👚 Get Blouse - R139", "https://www.temu.com/za/womens-blouses-shirts-o3-29.html", use_container_width=True)
st.write("")

# COMBO 3
st.markdown("""
<div style="background: linear-gradient(135deg, #0000ff, #00ccff); padding: 20px; border-radius: 25px; text-align: center; color: white;">
    <h2>❄️ COMBO 3: WINTER LOOK - Only R617!</h2>
    <p style="font-size: 20px;">🧶 Sweater R179 + 🧥 Coat R249 + 👖 Pants R189</p>
    <p>Was R717 - YOU SAVE R100!</p>
</div>
""", unsafe_allow_html=True)
c1,c2,c3 = st.columns(3)
with c1:
    st.link_button("🧶 Get Sweater - R179", "https://www.temu.com/za/womens-sweaters-o3-840.html", use_container_width=True)
with c2:
    st.link_button("🧥 Get Coat - R249", "https://www.temu.com/za/womens-coats-jackets-o3-721.html", use_container_width=True)
with c3:
    st.link_button("👖 Get Pants - R189", "https://www.temu.com/za/womens-pants-o3-30.html", use_container_width=True)
st.write("")
for p in categories:
    if search.lower() not in p["name"].lower():
        continue
    discount = int((1 - p["price"]/p["old"])*100)
    st.markdown(f"""
    <div class="big-card">
        <span class="hot-badge">{p['tag']}</span><br><br>
        <div class="big-emoji">{p['emoji']}</div>
        <h2>{p['name']}</h2>
        <p style="font-size:16px;">{p['why']}</p>
        <p><span class="old-price">Was R{p['old']}</span> &nbsp; <span class="big-price">FROM R{p['price']}</span></p>
        <span class="save-badge">SAVE {discount}% OFF!</span>
        <p>⭐⭐⭐⭐⭐ (4.9) | 🚚 Fast Delivery | ✅ In Stock</p>
    </div>
    """, unsafe_allow_html=True)
    col_a, col_b = st.columns(2)
    with col_a:
        st.link_button(f"🛍️ SHOP NOW - From R{p['price']} 👑", p["link"], use_container_width=True)
    with col_b:
        st.link_button(f"💬 WHATSAPP - Ask Size?", WHATSAPP_LINK, use_container_width=True)
    st.write("")

st.markdown("""
<div style="background:black; padding:25px; border-radius:25px; text-align:center; color:white;">
    <h2 style="color:#ffcc00;">👑 MafuthaFashion Shop</h2>
    <p style="font-size:18px;">Thank you for supporting MafuthaFashion while I sleep! 💤</p>
    <p>📱 WhatsApp: 076 115 6354 | TikTok | Instagram - Link in Bio!</p>
    <p>💬 WhatsApp me for size help - I reply fast!</p>
    <p style="font-size:12px;">Disclosure: Affiliate links - I earn a small commission at NO extra cost to you.</p>
</div>
""", unsafe_allow_html=True)
