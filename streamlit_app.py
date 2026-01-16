import streamlit as st

st.set_page_config(
    page_title="Dr. A.P.J. Abdul Kalam",
    page_icon="🇮🇳",
)

st.title("Dr. A.P.J. Abdul Kalam")
st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/6/6e/A._P._J._Abdul_Kalam.jpg/330px-A._P._J._Abdul_Kalam.jpg", width=200)

st.header("Biography")
st.write("""
Born on 15th October 1931 at Rameswaram in Tamil Nadu, Dr. Avul Pakir Jainulabdeen Abdul Kalam, specialized in Aeronautical Engineering from Madras Institute of Technology. Dr. Kalam made significant contribution as Project Director to develop India's first indigenous Satellite Launch Vehicle (SLV-III) which successfully injected the Rohini satellite in the near earth orbit in July 1980 and made India an exclusive member of Space Club. He was responsible for the evolution of ISRO's launch vehicle programme, particularly the PSLV configuration. After working for two decades in ISRO and mastering launch vehicle technologies, Dr. Kalam took up the responsibility of developing Indigenous Guided Missiles at Defence Research and Development Organisation as the Chief Executive of Integrated Guided Missile Development Programme (IGMDP). He was responsible for the development and operationalisation of AGNI and PRITHVI Missiles and for building indigenous capability in critical technologies through networking of multiple institutions. He was the Scientific Adviser to Defence Minister and Secretary, Department of Defence Research & Development from July 1992 to December 1999. During this period he led to the weaponisation of strategic missile systems and the Pokhran-II nuclear tests in collaboration with Department of Atomic Energy, which made India a nuclear weapon State. He also gave thrust to self-reliance in defence systems by progressing multiple development tasks and mission projects such as Light Combat Aircraft.
""")

st.header("Achievements and Awards")
st.write("""
- **Bharat Ratna (1997):** India's highest civilian award.
- **Padma Vibhushan (1990):** Second-highest civilian award.
- **Padma Bhushan (1981):** Third-highest civilian award.
- **Honorary doctorates** from 30 universities and institutions.
""")

st.header("Books")
st.write("""
- "Wings of Fire"
- "India 2020 - A Vision for the New Millennium"
- "My Journey"
- "Ignited Minds - Unleashing the power within India"
""")
