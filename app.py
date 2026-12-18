import streamlit as st

st.set_page_config(page_title="MafuthaFashion Shop 👑", page_icon="👑", layout="wide")

# --- YOUR LINK - AS YOU SAID! ---
YOUR_LINK = "https://www.temu.com/affiliate_account_activity.html?_x_ads_csite=pc_bottom_union"

# --- BIG + ATTRACTIVE STYLE ---
st.markdown("""
<style>
    .main { background: #fff0f5; }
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

# --- TRUST BAR ---
c1,c2,c3,c4 = st.columns(4)
c1.metric("🔥 SOLD", "2,500+")
c2.metric("⭐ RATING", "4.9/5")
c3.metric("🚚 DELIVERY", "2-4 Days")
c4.metric("💰 FROM", "Only R99!")

products = [
    {"name": "Oversized Hoodie - Beige / Black", "price": 179, "old": 499, "emoji": "🧥", "tag": "🔥 BEST SELLER - 500+ Sold!"},
    {"name": "Chiffon Midi Dress Floral", "price": 149, "old": 450, "store": "SHEIN", "emoji": "👗", "tag": "✨ NEW - TRENDING!"},
    {"name": "Crossbody Chest Bag", "price": 199, "old": 450, "store": "Temu", "emoji": "🎒", "tag": "📱 VIRAL ON TIKTOK!"},
    {"name": "Wide-Leg Linen Pants", "price": 189, "old": 599, "store": "SHEIN", "emoji": "👖", "tag": "👑 MAFUTHA PICK!"},
    {"name": "Bucket Hat Satin-Lined", "price": 99, "old": 299, "store": "Temu", "emoji": "🧢", "tag": "💰 UNDER R100!"},
    {"name": "Maxi Dress Puff Sleeve", "price": 199, "old": 499, "store": "SHEIN", "emoji": "👗", "tag": "💃 PARTY READY!"},
    {"name": "Cargo Shorts Men", "price": 129, "old": 299, "store": "Temu", "emoji": "🩳", "tag": "🔥 HOT SALE!"},
    {"name": "Heavyweight Tee Oversized", "price": 199, "old": 699, "store": "SHEIN", "emoji": "👕", "tag": "⭐ PREMIUM!"},
    {"name": "Pleated Skirt Black", "price": 159, "old": 450, "store": "SHEIN", "emoji": "👗", "tag": "✨ TRENDING!"},
    {"name": "Faux Leather Tote Bag", "price": 229, "old": 650, "store": "SHEIN", "emoji": "👜", "tag": "💎 LUXURY LOOK!"},
    {"name": "Satin Bonnet + Edge Brush Set", "price": 99, "old": 250, "store": "Temu", "emoji": "👑", "tag": "🇿🇦 SA FAVOURITE!"},
    {"name": "Chunky Sneakers White", "price": 299, "old": 899, "store": "Temu", "emoji": "👟", "tag": "🔥 1000+ Sold!"},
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
