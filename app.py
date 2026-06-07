import streamlit as st
from pyzbar.pyzbar import decode
from PIL import Image

# Konfiguration der Streamlit-Seite
st.set_page_config(page_title="QR / EAN Scanner", page_icon="📷")

st.title("📷 QR-Code & EAN Scanner")
st.write("Scanne einen QR-Code oder Barcode über die Kamera oder lade ein Bild hoch. Der enthaltene Code (z.B. die EAN-Nummer) wird direkt ausgelesen.")

# Auswahl der Eingabemethode
option = st.radio("Wähle eine Eingabemethode:", ("Kamera nutzen", "Bild hochladen"))

image_data = None

# Kamera-Input oder Datei-Upload anzeigen
if option == "Kamera nutzen":
    image_data = st.camera_input("Mache ein Foto vom QR-Code / Barcode")
else:
    image_data = st.file_uploader("Lade ein Bild hoch", type=['png', 'jpg', 'jpeg'])

# Wenn ein Bild vorhanden ist (egal aus welcher Quelle)
if image_data is not None:
    try:
        # Bild mit PIL öffnen
        image = Image.open(image_data)
        
        # Bild decodieren (Sucht automatisch nach QR-Codes und Barcodes)
        with st.spinner("Scanne Bild..."):
            decoded_objects = decode(image)

        if decoded_objects:
            st.success("Code erfolgreich gescannt!")
            
            for obj in decoded_objects:
                # Daten aus Byte-Format in String umwandeln
                data = obj.data.decode('utf-8')
                barcode_type = obj.type
                
                # Großes Element zur Anzeige der Nummer
                st.metric(label=f"Code (Typ: {barcode_type})", value=data)
                
                # Wenn es explizit als EAN-13 oder EAN-8 erkannt wurde
                if "EAN" in barcode_type:
                    st.info(f"Die gescannte EAN-Nummer lautet: **{data}**")
                elif barcode_type == "QRCODE":
                    st.info(f"Der QR-Code enthält folgenden Text/Code: **{data}**")
                    
        else:
            st.error("Kein QR-Code oder Barcode gefunden. Bitte achte auf gute Beleuchtung und einen klaren Fokus.")
            
    except Exception as e:
        st.error(f"Es gab einen Fehler bei der Bildverarbeitung: {e}")
