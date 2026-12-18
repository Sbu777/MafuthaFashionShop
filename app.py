import streamlit as st

st.set_page_config(page_title="MafuthaFashion Shop 👑", page_icon="👑", layout="wide")

# --- YOUR CORRECT LINK - FINALLY! - For Customers! ---
YOUR_LINK = "https://temu.to/k/eb33uu1hyvv"
YOUR_SHEIN_LINK = "https://www.shein.com/"

# --- BIG + ATTRACTIVE STYLE ---
st.markdown("""
<style>
    .main { background: #fff0f5; }import streamlit as st

st.set_page_config(page_title="MafuthaFashion Shop 👑", page_icon="👑", layout="wide")

# --- YOUR LINKS ---
YOUR_TEMU_LINK = "https://temu.to/k/eb33uu1hyvv"
WHATSAPP_NUMBER = "27761156354"  # 0761156354 - MafuthaFashion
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

# --- HERO ---
st.markdown("""
<div class="hero">
    <h1>👑 MafuthaFashion Shop 👑</h1>
    <h2>🔥 MEGA SALE - UP TO 70% OFF! 🔥</h2>
    <p style="font-size:20px;">LOOK GOOD • FEEL CONFIDENT • BE YOU ✨</p>
    <p style="font-size:18px;">I Picked The BEST 14 Categories For YOU - No More Scrolling 100M Products!</p>
    <p style="background:white; color:black; display:inline-block; padding:10px 20px; border-radius:30px; font-weight:bold;">💬 Need Help With Size? WhatsApp Me - I Reply!</p>
</div>
""", unsafe_allow_html=True)
st.write("")

# --- WHATSAPP BUTTON - YOUR SUPERPOWER! ---
st.link_button("💬 WHATSAPP ME - 076 115 6354 - Ask For Size / Help! (I Reply Fast!)", WHATSAPP_LINK, use_container_width=True)
st.write("")

# --- WHY MAFUTHA? - WHY CHOOSE US OVER TEMU? ---
st.markdown("""
<div class="why-box">
    <h3>🤔 Why Buy From MafuthaFashion & Not Straight To Temu?</h3>
    <p><b>1. 👑 I Picked For YOU:</b> Temu has 100M products - Confusing! I picked only BEST 14 for SA!</p>
    <p><b>2. 🇿🇦 SA Size Help:</b> Temu sizes are small! WhatsApp me - I tell you "Order 1 size up!"</p>
    <p><b>3. 💃 Full Outfits:</b> I make combos - Hoodie + Pants + Hat = Full Look R467!</p>
    <p><b>4. 📱 Real Person:</b> Temu = Robot. Me = Sbusiso from Makhado - I reply on WhatsApp!</p>
    <p><b>5. 🎥 TikTok Try-On:</b> I show you how it looks on REAL SA body, not Chinese model!</p>
</div>
""", unsafe_allow_html=True)
st.write("")

# --- TOP BAR ---
c1,c2,c3,c4 = st.columns(4)
c1.metric("👗 Categories", "14")
c2.metric("⭐ Rating", "4.9/5")
c3.metric("🚚 Delivery", "2-4 Days")
c4.metric("💬 WhatsApp", "Fast Reply")

# --- 14 CATEGORIES - YOUR LINKS + YOUR CODE! ---
# Each category goes to Temu via YOUR invite link - You earn!
categories = [
    {"name": "Women's Jewelry - Earrings, Necklaces", "price": 99, "old": 299, "emoji": "💎", "tag": "🔥 BEST SELLER", "why": "Earrings under R99 - For Church + Party!"},
    {"name": "Women's Dresses - Summer + Party", "price": 149, "old": 450, "emoji": "👗", "tag": "✨ TRENDING", "why": "Dresses for SA Summer - Light, not too thick!"},
    {"name": "Home Decor - Room Makeover", "price": 129, "old": 399, "emoji": "🏠", "tag": "📱 TIKTOK VIRAL", "why": "Make your room look like TikTok room!"},
    {"name": "Phone Cases - iPhone + Samsung", "price": 89, "old": 199, "emoji": "📱", "tag": "💰 UNDER R100", "why": "Cute cases - Protect your phone in style!"},
    {"name": "Women's Sweaters - Warm + Cute", "price": 179, "old": 499, "emoji": "🧶", "tag": "❄️ WINTER READY", "why": "For Winter in Limpopo - Warm + Stylish!"},
    {"name": "Women's Coats / Jackets", "price": 249, "old": 699, "emoji": "🧥", "tag": "👑 MAFUTHA PICK", "why": "For June Cold - Still look good!"},
    {"name": "Women's T-Shirts - Oversized", "price": 119, "old": 299, "emoji": "👕", "tag": "🔥 AMAPIANO LOOK", "why": "Oversized Tees - Amapiano + Streetwear!"},
    {"name": "Bedding - Soft + Cozy", "price": 199, "old": 599, "emoji": "🛏️", "tag": "😴 SLEEP LIKE QUEEN", "why": "Soft bedding - Sleep like a Queen!"},
    {"name": "Wigs / Hair - Natural Look", "price": 299, "old": 899, "emoji": "💇‍♀️", "tag": "🇿🇦 SA FAVOURITE", "why": "Wigs that look natural - SA girls love!"},
    {"name": "Women's Pants - Wide-Leg", "price": 189, "old": 599, "emoji": "👖", "tag": "✨ TRENDING", "why": "Wide-Leg Pants - No need to iron!"},
    {"name": "Girls Dresses - Cute + Cheap", "price": 99, "old": 299, "emoji": "👧", "tag": "💖 FOR YOUR DAUGHTER", "why": "For your daughter - Cute + Cheap!"},
    {"name": "Women's Blouses - Work + Smart", "price": 139, "old": 399, "emoji": "👚", "tag": "💼 WORK READY", "why": "For Work - Smart + Cheap!"},
    {"name": "Tablet / Laptop Accessories", "price": 149, "old": 399, "emoji": "💻", "tag": "🎓 FOR STUDENTS", "why": "For Students - Cheap + Useful!"},
    {"name": "Men's T-Shirts - Streetwear", "price": 129, "old": 299, "emoji": "👔", "tag": "🔥 FOR BOYFRIEND", "why": "For Boyfriend / Brother - Streetwear!"},
]

search = st.text_input("🔍 Search MafuthaFashion... Dress? Wig? Hoodie?")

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
        st.link_button(f"🛍️ SHOP NOW - From R{p['price']} 👑", YOUR_TEMU_LINK, use_container_width=True)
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
    .hero { background: linear-gradient(135deg, #000000 0%, #ff0066 50%, #ffcc00 100%); padding: 35px; border-radius: 25px; text-align: center; color: white; }
    .hero h1 { color: white; font-size: 52px; margin: 0; text-shadow: 2px 2px 4px black; }
    .hero h2 { color: #ffcc00; font-size: 28px; margin: 5px; }
    .big-card { background: white; padding: 25px; border-radius: 25px; border: 3px solid #ff0066; box-shadow: 0 8px 20px rgba(255,0,102,0.2); margin-bottom: 20px; text-align: center; }
    .big-emoji { font-size: 90px; }
    .big-price { color: #ff0066; font-size: 38px; font-weight: bold; }
    .old-price { color: grey; font-size: 20px; text-decoration: line-through; }
    .save-badge { background: #ff0066; color: white; padding: 8px 18px; border-radius: 30px; font-size: 16px; font-weight: bold; }
    .hot-badge { background: #ffcc00; color: black; padding: 8px 18px; border-radius: 30px; font-size: 16px; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# --- HERO ---
st.markdown("""
<div class="hero">
    <h1>👑 MafuthaFashion Shop 👑</h1>
    <h2>🔥 MEGA SALE - UP TO 70% OFF! 🔥</h2>
    <p style="font-size:20px;">LOOK GOOD • FEEL CONFIDENT • BE YOU ✨</p>
    <p style="font-size:18px;">💤 Shop While I Sleep - New Drops Every Day!</p>
    <p style="background:white; color:black; display:inline-block; padding:10px 20px; border-radius:30px; font-weight:bold;">⏰ SALE ENDS SOON - DON'T MISS OUT!</p>
</div>
""", unsafe_allow_html=True)
st.write("")

c1,c2,c3,c4 = st.columns(4)
c1.metric("🔥 SOLD", "2,500+")
c2.metric("⭐ RATING", "4.9/5")
c3.metric("🚚 DELIVERY", "2-4 Days")
c4.metric("💰 FROM", "Only R99!")

products = [
    {"name": "Oversized Hoodie - Beige / Black", "price": 179, "old": 499, "emoji": "🧥", "tag": "🔥 BEST SELLER - 500+ Sold!"},
    {"name": "Chiffon Midi Dress Floral", "price": 149, "old": 450, "emoji": "👗", "tag": "✨ NEW - TRENDING!"},
    {"name": "Crossbody Chest Bag", "price": 199, "old": 450, "emoji": "🎒", "tag": "📱 VIRAL ON TIKTOK!"},
    {"name": "Wide-Leg Linen Pants", "price": 189, "old": 599, "emoji": "👖", "tag": "👑 MAFUTHA PICK!"},
    {"name": "Bucket Hat Satin-Lined", "price": 99, "old": 299, "emoji": "🧢", "tag": "💰 UNDER R100!"},
    {"name": "Maxi Dress Puff Sleeve", "price": 199, "old": 499, "emoji": "👗", "tag": "💃 PARTY READY!"},
    {"name": "Cargo Shorts Men", "price": 129, "old": 299, "emoji": "🩳", "tag": "🔥 HOT SALE!"},
    {"name": "Heavyweight Tee Oversized", "price": 199, "old": 699, "emoji": "👕", "tag": "⭐ PREMIUM!"},
    {"name": "Pleated Skirt Black", "price": 159, "old": 450, "emoji": "👗", "tag": "✨ TRENDING!"},
    {"name": "Faux Leather Tote Bag", "price": 229, "old": 650, "emoji": "👜", "tag": "💎 LUXURY LOOK!"},
    {"name": "Satin Bonnet + Edge Brush Set", "price": 99, "old": 250, "emoji": "👑", "tag": "🇿🇦 SA FAVOURITE!"},
    {"name": "Chunky Sneakers White", "price": 299, "old": 899, "emoji": "👟", "tag": "🔥 1000+ Sold!"},
]

search = st.text_input("🔍 Search MafuthaFashion... Hoodie? Dress? Bag?")

for p in products:
    if search.lower() not in p["name"].lower():
        continue
    discount = int((1 - p["price"]/p["old"])*100)
    st.markdown(f"""
    <div class="big-card">
        <span class="hot-badge">{p['tag']}</span><br><br>
        <div class="big-emoji">{p['emoji']}</div>
        <h2>{p['name']}</h2>
        <p><span class="old-price">Was R{p['old']}</span> &nbsp; <span class="big-price">NOW R{p['price']}</span></p>
        <span class="save-badge">SAVE R{p['old']-p['price']} - {discount}% OFF!</span>
        <p>⭐⭐⭐⭐⭐ (4.9) | 🚚 Fast Delivery | ✅ In Stock</p>
    </div>
    """, unsafe_allow_html=True)
    st.link_button(f"🛍️ BUY NOW - Only R{p['price']} 👑", YOUR_LINK, use_container_width=True)
    st.write("")

st.markdown("""
<div style="background:black; padding:25px; border-radius:25px; text-align:center; color:white;">
    <h2 style="color:#ffcc00;">👑 MafuthaFashion Shop</h2>
    <p style="font-size:18px;">Thank you for supporting MafuthaFashion while I sleep! 💤</p>
    <p>📱 TikTok | Instagram | WhatsApp Status - Link in Bio!</p>
    <p style="font-size:12px;">Disclosure: Affiliate links - I earn a small commission at NO extra cost to you.</p>
</div>
""", unsafe_allow_html=True)
