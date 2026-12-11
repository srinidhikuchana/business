import streamlit as st
from html import escape

st.set_page_config(page_title='ReelRise | Reel Promotion', page_icon='✦', layout='wide', initial_sidebar_state='collapsed')
FORM_URL = 'https://forms.gle/L5jPfg2AGiyVi9HR9'
EMAIL = 'rb9682100@gmail.com'
# Publish only authentic feedback with the customer's permission.
REVIEWS = [{'name': n, 'quote': '', 'approved': False} for n in ['Sneha Gupta', 'Ankur', 'Aruna Reddy']]
CSS = '''<style>
.stApp {background:#f8f7fc;color:#211b35;} .block-container{max-width:1180px;padding-top:2rem;padding-bottom:2rem;} header[data-testid="stHeader"]{background:transparent;} h1,h2,h3,p{color:inherit;} [data-testid="stMarkdownContainer"] a{color:#6740c4;} .hero{background:linear-gradient(125deg,#20133e,#5531a0 70%,#8756c9);color:white;border-radius:28px;padding:clamp(28px,6vw,76px);margin:22px 0;} .hero h1{font-size:clamp(38px,6vw,70px);line-height:1.05;color:white;letter-spacing:-2px;margin:18px 0;} .hero p{color:#e8dff9;max-width:650px;font-size:19px;} .eyebrow{font-size:12px;font-weight:800;letter-spacing:2px;text-transform:uppercase;} .cta{display:inline-block;background:#fff;color:#4b2790!important;padding:14px 24px;border-radius:10px;text-decoration:none;font-weight:800;margin-top:12px;} .panel{background:white;border:1px solid #e8e2f3;border-radius:20px;padding:25px;min-height:150px;margin-bottom:12px;box-shadow:0 8px 24px #33205a08;} .panel h3{margin:8px 0;color:#25183e;} .panel p
</style>'''
st.markdown(CSS,unsafe_allow_html=True)
st.markdown('<div class="brand">✦ ReelRise<span style="color:#a78bda">.</span></div>',unsafe_allow_html=True)
page=st.radio('Navigation',['Home','About us','Pricing','Resources','Reviews','Contact'],horizontal=True,label_visibility='collapsed')

def panel(title, body, tag=''):
    st.markdown(f'<div class="panel">{f"<span class=tag>{escape(tag)}</span>" if tag else ""}<h3>{escape(title)}</h3><p>{escape(body)}</p></div>',unsafe_allow_html=True)

def book(label='Interested · Request an order'):
    st.link_button(label, FORM_URL, use_container_width=True)

def pricing():
    st.header('Simple, transparent pricing')
    st.write('Choose a requested view target. Promotion method, feasibility and delivery estimate are confirmed before payment.')
    for col,(views,price) in zip(st.columns(4),[(1000,100),(5000,200),(10000,300),(20000,500)]):
        with col:
            st.markdown(f'<div class="panel"><span class="tag">VIEW TARGET</span><h3>{views:,} views</h3><div class="price">₹{price}</div><p>₹{price//2} advance<br>₹{price//2} after completion</p><div class="muted">Subject to order confirmation</div></div>',unsafe_allow_html=True)
            book('Interested')
    st.caption('Select the package again in the order form. No payment is collected on this website.')

def process():
    st.header('From request to completion')
    for c,(t,b) in zip(st.columns(4),[('01 · Request','Submit your reel link and package.'),('02 · Confirm','We aim to email within 2–3 hours with the method, terms and estimate.'),('03 · Start','Pay 50% after accepting the confirmed details.'),('04 · Complete','Pay the balance after agreed completion, or receive a refund of your advance if we fail to deliver.')]):
        with c: panel(t,b)

def reviews():
    st.header('Customer feedback')
    approved=[r for r in REVIEWS if r['approved'] and r['quote'].strip()]
    if not approved:
        panel('Reviews coming soon','We will publish genuine customer feedback with permission. No customer ratings have been published yet.')
    else:
        for r in approved: panel(r['name'],r['quote'])

def faq():
    st.header('Frequently asked questions')
    for q,a in [('When will I hear back?','We aim to email within 2–3 hours. Delivery estimates are confirmed separately.'),('How do payments work?','50% in advance after confirmation, and 50% after successful completion.'),('What if my order is not fulfilled?','If we fail to meet the agreed requirements, your advance will be fully refunded.'),('Do you need my password?','No. Never share your password, OTP or account login details.'),('Are views guaranteed to generate followers?','No. Views do not guarantee followers, likes, sales or comments. Use platform-compliant promotion only.'),('How is promotion performed?','Ask for the specific method and any risks before paying. We do not claim organic or verified views without evidence.')]:
        with st.expander(q): st.write(a)

if page=='Home':
    st.markdown(f'<div class="hero"><div class="eyebrow">REEL PROMOTION · SIMPLE PRICING</div><h1>Give your content<br>room to grow.</h1><p>Explore affordable reel promotion packages, clear payment terms and personal email support.</p><a class="cta" href="{FORM_URL}" target="_blank" rel="noopener">Explore an order ↗</a></div>',unsafe_allow_html=True)
    for c,(t,b) in zip(st.columns(3),[('50% upfront','Clear split-payment terms.'),('Refund commitment','Advance refunded if agreed requirements are not met.'),('Account privacy','No passwords or OTPs requested.')]):
        with c: panel(t,b)
    pricing(); process(); reviews()
elif page=='About us':
    st.header('What is ReelRise?'); st.write('ReelRise is a reel promotion service for creators exploring affordable ways to increase visibility. Our approach is to confirm the scope, promotion method and payment terms before an order begins.')
    panel('Our commitment','Transparent pricing, clear communication and no requests for account credentials. We encourage platform-compliant promotion and do not promise organic engagement without evidence.')
    process(); book()
elif page=='Pricing': pricing(); process(); faq()
elif page=='Resources':
    st.header('Creator resources'); st.write('Practical ways to improve your content and reach.')
    for t,b in [('Make the first seconds count','Open with a clear hook that gives viewers a reason to keep watching.'),('Use captions','Add readable captions and relevant keywords to make your content accessible.'),('Track your insights','Compare watch time, shares and saves to learn which reels resonate.'),('Promote responsibly','Use legitimate advertising and avoid artificial engagement that may violate platform rules.')]: panel(t,b)
    st.markdown('[Instagram Help Center](https://help.instagram.com/) · [Meta for Business](https://www.facebook.com/business/)'); faq()
elif page=='Reviews': reviews(); st.write('Already used our service? Send your genuine feedback to our support email.'); st.markdown(f'[Email your feedback](mailto:{EMAIL})')
elif page=='Contact':
    st.header('Get in touch'); panel('Email support',EMAIL+' · We aim to respond within 2–3 hours.'); st.markdown(f'[Send an email](mailto:{EMAIL})'); book(); faq()
st.markdown(f'<div class="footer"><b>✦ ReelRise</b><br>Independent service; not affiliated with Instagram or Meta.<br>Support: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Order terms and promotion method must be confirmed before payment. Only submit information necessary for your order.</div>',unsafe_allow_html=True)
