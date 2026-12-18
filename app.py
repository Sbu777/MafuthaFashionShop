import streamlit as st

st.set_page_config(page_title="MafuthaFashion Shop 👑", page_icon="👑", layout="wide")

# --- YOUR TEMU LINK - FROM YOU! ---
YOUR_TEMU_LINK = "https://www.temu.com/affiliate_account_activity.html?_x_ads_csite=pc_bottom_union"
# 👆 When you get your temu.to/k/... link from "Invite to get R220", replace the line above with it!
YOUR_SHEIN_LINK = "https://www.shein.com/"

# --- BEAUTIFUL STYLE - Pink + Black + Gold ---
st.markdown("""
<style>
    .main { background: #fff5f7; }
    .hero { background: linear-gradient(135deg, #000000 0%, #ff4d8d 100%); padding: 30px; border-radius: 20px; text-align: center; color: white; }
    .hero h1 { color: #ffd700; font-size: 45px; margin: 0; }
    .hero p { color: white; font-size: 18px; }
    .card { background: white; padding: 20px; border-radius: 20px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); border: 2px solid #ffe0ec; margin-bottom: 15px; }
    .price { color: #ff4d8d; font-size: 24px; font-weight: bold; }
    .old { color: grey; text-decoration: line-through; }
    .badge { background: #ffd700; color: black; padding: 3px 10px; border-radius: 20px; font-weight: bold; font-size: 12px; }
    .save { background: #ff4d8d; color: white; padding: 3px 10px; border-radius: 20px; font-size: 12px; }
</style>
""", unsafe_allow_html=True)

# --- HERO BANNER ---
st.markdown("""
<div class="hero">
    <h1>👑 MafuthaFashion Shop</h1>
    <p>LOOK GOOD • FEEL CONFIDENT • BE YOU ✨</p>
    <p>🔥 New Collection In Store NOW - Under R500! 🔥</p>
    <p>💤 Shop While I Sleep - New Drops Every Day!</p>
</div>
""", unsafe_allow_html=True)

st.write("")

# --- TOP BAR ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("👗 Products", "10+")
col2.metric("⭐ Rating", "4.9 / 5")
col3.metric("🚚 Delivery", "Fast")
col4.metric("💰 From", "R149")

products = [
    {"name": "Oversized Hoodie - Beige", "price": 299, "old": 499, "store": "Temu", "link": YOUR_TEMU_LINK, "emoji": "🧥", "tag": "BEST SELLER"},
    {"name": "Wide-Leg Linen Pants", "price": 349, "old": 599, "store": "SHEIN", "link": YOUR_SHEIN_LINK, "emoji": "👖", "tag": "TRENDING"},
    {"name": "Chiffon Midi Dress Floral", "price": 249, "old": 450, "store": "SHEIN", "link": YOUR_SHEIN_LINK, "emoji": "👗", "tag": "NEW"},
    {"name": "Crossbody Chest Bag", "price": 299, "old": 450, "store": "Temu", "link": YOUR_TEMU_LINK, "emoji": "🎒", "tag": "VIRAL"},
    {"name": "Bucket Hat Satin-Lined", "price": 179, "old": 299, "store": "Temu", "link": YOUR_TEMU_LINK, "emoji": "🧢", "tag": "HOT"},
    {"name": "Maxi Dress Puff Sleeve", "price": 279, "old": 499, "store": "SHEIN", "link": YOUR_SHEIN_LINK, "emoji": "👗", "tag": "NEW"},
    {"name": "Cargo Shorts Men", "price": 149, "old": 299, "store": "Temu", "link": YOUR_TEMU_LINK, "emoji": "🩳", "tag": "SALE"},
    {"name": "Heavyweight Tee Oversized", "price": 449, "old": 699, "store": "SHEIN", "link": YOUR_SHEIN_LINK, "emoji": "👕", "tag": "PREMIUM"},
    {"name": "Pleated Skirt Black", "price": 279, "old": 450, "store": "SHEIN", "link": YOUR_SHEIN_LINK, "emoji": "👗", "tag": "TRENDING"},
    {"name": "Faux Leather Tote Bag", "price": 399, "old": 650, "store": "SHEIN", "link": YOUR_SHEIN_LINK, "emoji": "👜", "tag": "LUXURY"},
]

search = st.text_input("🔍 Search MafuthaFashion... e.g. Hoodie, Dress, Bag")

for p in products:
    if search.lower() not in p["name"].lower():
        continue
    st.markdown(f"""
    <div class="card">
        <span class="badge">{p['tag']}</span> <span class="save">SAVE R{p['old']-p['price']}</span>
        <h3>{p['emoji']} {p['name']}</h3>
        <p><span class="old">R{p['old']}</span> <span class="price">R{p['price']}</span> &nbsp; | &nbsp; Store: {p['store']} ⭐ 4.9</p>
    </div>
    """, unsafe_allow_html=True)
    st.link_button(f"🛍️ BUY NOW - {p['store']} 👑", p["link"], use_container_width=True)

st.markdown("""
<div style="background:black; padding:20px; border-radius:20px; text-align:center; color:white;">
    <h3 style="color:#ffd700;">👑 MafuthaFashion Shop</h3>
    <p>Thank you for supporting MafuthaFashion while I sleep! 💤</p>
    <p>📱 TikTok | Instagram | WhatsApp Status - Link in Bio!</p>
    <p style="font-size:12px;">Disclosure: Affiliate links - I earn a small commission at NO extra cost to you.</p>
</div>
""", unsafe_allow_html=True)
