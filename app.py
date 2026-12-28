import os
import requests
import streamlit as st

st.set_page_config(page_title="Digital Ghost", page_icon="👻")
st.title("👻 Digital Ghost")
st.write("You deleted your account. Did the internet?")

SITES = {
    "GitHub": ("https://api.github.com/users/{}", "https://github.com/{}"),
    "DEV": ("https://dev.to/api/users/by_username?url={}", "https://dev.to/{}"),
}
MANUAL = {
    "Instagram": "https://instagram.com/{}",
    "X": "https://x.com/{}",
    "Facebook": "https://facebook.com/{}",
}

name = st.text_input("Your username").strip().lstrip("@")
mine = st.checkbox("This is my own username")

if name and mine:
    ok = name.replace("_", "").replace("-", "").replace(".", "").isalnum()
    if not ok:
        st.error("Use letters, numbers, dot, dash and underscore only.")
        st.stop()

    st.subheader("Automatic check")
    for site, (api, page) in SITES.items():
        try:
            code = requests.get(api.format(name), timeout=8).status_code
        except requests.RequestException:
            code = None
        if code == 200:
            st.write(f"⚠️ {site}: account found: {page.format(name)}")
        elif code == 404:
            st.write(f"✅ {site}: not found")
        else:
            st.write(f"❔ {site}: could not check")

    st.subheader("Check these yourself")
    for site, url in MANUAL.items():
        st.link_button(site, url.format(name))
    st.link_button("Search Google", f'https://www.google.com/search?q="{name}"')

    st.subheader("Removal request")
    target = st.text_input("Which site?")
    if target:
        st.text_area(
            "Copy and send",
            f"""Subject: Request to delete my data

Hello {target} team,

Please delete my account "{name}" and the personal data linked to it.
Please confirm once this is done.

Thank you""",
            height=220,
        )

if os.getenv("STRIPE_LINK"):
    st.link_button("Upgrade to Pro (test)", os.getenv("STRIPE_LINK"))
