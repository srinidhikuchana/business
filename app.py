import streamlit as st

st.set_page_config(page_title='Reel Promotion', page_icon='🎬', layout='wide')
# Replace with your published Google Form responder URL.
FORM_URL = 'https://forms.gle/L5jPfg2AGiyVi9HR9'
# Optional: replace with the entry ID of the package question from a prefilled form link.
PACKAGE_ENTRY = ''
from urllib.parse import urlencode

st.markdown('''<style>
.stApp {background: #100d19; color: #fff;}
[data-testid="stHeader"] {background: transparent;}
.hero {text-align:center;padding:45px 12px 30px;}
.hero h1 {font-size:clamp(32px,6vw,60px);color:#fff;line-height:1.1;}
.hero span {color:#f7a5d9;}
.hero p {color:#c7bfd5;font-size:18px;}
.package {border:1px solid #544260;border-radius:20px;padding:24px 12px;text-align:center;background:linear-gradient(145deg,#261b35,#191322);margin-bottom:12px;}
.package h2 {color:#fff;font-size:38px;margin:8px 0;}
.package h3 {color:#f7a5d9;font-size:30px;margin:4px 0;}
.package p {color:#c7bfd5;}
[data-testid="stLinkButton"] a {background:#9c326f;color:white;border:0;border-radius:12px;}
</style>''', unsafe_allow_html=True)
st.markdown('<div class="hero"><span>INSTAGRAM REEL PROMOTION</span><h1>Give your reels<br>more visibility.</h1><p>Choose a promotion package and send us your request.</p></div>', unsafe_allow_html=True)
packages=[('1K',100),('5K',200),('10K',300),('20K',500)]
for start in (0,2):
    cols=st.columns(2)
    for col,(views,price) in zip(cols,packages[start:start+2]):
        with col:
            st.markdown(f'<div class="package"><p>REQUESTED VIEW TARGET</p><h2>{views} Views</h2><h3>₹{price}</h3><p>Reel promotion request</p></div>',unsafe_allow_html=True)
            if FORM_URL:
                url=FORM_URL
                if PACKAGE_ENTRY:
                    url += ('&' if '?' in url else '?') + urlencode({PACKAGE_ENTRY:f'{views} views – ₹{price}'})
                st.link_button('Interested',url,use_container_width=True)
            else:
                st.button('Interested',key=views,disabled=True,use_container_width=True)
if not FORM_URL:
    st.info('Setup required: add your published Google Form URL in app.py to enable the Interested buttons.')
st.divider()
st.subheader('How it works')
st.write('1. Choose a package.  2. Submit your reel details.  3. Receive confirmation and promotion details before payment.')
st.caption('View targets are not guaranteed. Promotion methods, estimated delivery and refund terms should be confirmed before payment. Never share your Instagram password or OTP. Use promotion methods that comply with Instagram policies.')
