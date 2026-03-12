import codecs
import re

file_path = r'c:\Users\enzo.lorne\Documents\DEV_SIG\table_recap\SITE WEB ARTHORIZONS\index.html'

with codecs.open(file_path, 'r', 'utf-8') as f:
    text = f.read()

# 1. Logos in nav and footer
nav_logo_old = r'<div class="logo">\s*<!-- Remplacement du SVG par le logo ART-Horizons -->\s*<img src="images/logo_ART_HORIZONS.png" alt="Logo ART-Horizons" style="height: 45px; object-fit: contain;">\s*</div>'
nav_logo_new = """<div class="logo">
            <!-- Ajout du logo ARTELIA à côté -->
            <img src="images/logo_ARTELIA.jpg" alt="Logo ARTELIA" style="height: 40px; object-fit: contain; margin-right: 15px; border-right: 2px solid #ddd; padding-right: 15px;">
            <img src="images/logo_ART_HORIZONS.png" alt="Logo ART-Horizons" style="height: 45px; object-fit: contain;">
        </div>"""
text = re.sub(nav_logo_old, nav_logo_new, text)

footer_logo_old = r'<div class="footer-logo">\s*<img src="images/logo_ART_HORIZONS.png" alt="Logo ART-Horizons" style="height: 60px;">\s*</div>'
footer_logo_new = """<div class="footer-logo">
            <img src="images/logo_ARTELIA.jpg" alt="Logo ARTELIA" style="height: 50px; border-radius: 4px;">
            <img src="images/logo_ART_HORIZONS.png" alt="Logo ART-Horizons" style="height: 60px;">
        </div>"""
text = re.sub(footer_logo_old, footer_logo_new, text)


# 2. Update btn-download css
btn_css_old = r"""        \.btn-download \{
            background: var\(--secondary\);
            color: white;
            padding: 12px 24px;
            border-radius: 8px; /\* Factorisation : carre adouci plus moderne \*/
            text-decoration: none;
            font-weight: 600;
            letter-spacing: 0\.5px;
            box-shadow: 0 4px 6px rgba\(0, 0, 0, 0\.1\);
            transition: all 0\.3s ease;
        \}

        \.btn-download:hover \{
            background: #007A33;
            transform: translateY\(-3px\);
            box-shadow: 0 8px 15px rgba\(0, 150, 64, 0\.3\);
        \}"""
btn_css_new = """        .btn-download {
            background: linear-gradient(135deg, var(--secondary), #00B140);
            color: white;
            padding: 12px 28px;
            border-radius: 30px; /* Forme de pilule plus moderne */
            text-decoration: none;
            font-weight: 600;
            letter-spacing: 0.5px;
            box-shadow: 0 8px 15px rgba(0, 150, 64, 0.2);
            transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
            border: 2px solid transparent; /* Prévient les sauts au survol */
            display: inline-flex;
            align-items: center;
            justify-content: center;
        }

        .btn-download:hover {
            transform: translateY(-4px);
            box-shadow: 0 12px 25px rgba(0, 150, 64, 0.35);
            filter: brightness(1.05); /* Augmente la luminosité */
        }"""
text = re.sub(btn_css_old.replace('\n', '\r?\n'), btn_css_new, text)

# 3. Update header CSS
header_css_old = r"""        header \{
            background: var\(--gradient\);
            color: white;
            padding: 100px 5% 150px;
            text-align: center;
            clip-path: polygon\(0 0, 100% 0, 100% 90%, 0 100%\);
        \}"""
header_css_new = """        header {
            background: var(--gradient);
            color: white;
            padding: 120px 5% 180px;
            text-align: center;
            /* Courbe douce au lieu de l'angle droit (Configuration réimaginée) */
            clip-path: ellipse(150% 100% at 50% 0%);
        }"""
text = re.sub(header_css_old.replace('\n', '\r?\n'), header_css_new, text)

# 4. Update .card CSS
card_css_old = r"""        \.card \{
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 8px 20px rgba\(0, 0, 0, 0\.05\);
            transition: all 0\.4s cubic-bezier\(0\.175, 0\.885, 0\.32, 1\.275\); 
            border: 1px solid rgba\(0, 0, 0, 0\.05\);
            border-left: 5px solid var\(--secondary\);
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
        \}

        \.card:hover \{
            transform: translateY\(-8px\) scale\(1\.02\);
            box-shadow: 0 15px 30px rgba\(0, 0, 0, 0\.1\);
        \}

        \.card h3 \{
            color: var\(--primary\);
            margin-bottom: 15px;
            font-size: 1\.2rem;
            display: flex;
            align-items: center;
            gap: 12px;
        \}

        \.card-icon \{
            font-size: 1\.8rem;
            background: rgba\(0, 150, 64, 0\.1\);
            width: 50px;
            height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 10px;
            color: var\(--secondary\);
            margin-bottom: 15px;
        \}"""
card_css_new = """        .card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px); /* Effet "Glassmorphism" */
            padding: 40px 25px;
            border-radius: 24px; /* Coins très arrondis : forme plus organique */
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.04);
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); 
            border: 1px solid rgba(255, 255, 255, 0.8);
            border-bottom: 5px solid var(--secondary); /* Barre de couleur en bas pour asseoir la carte */
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            text-align: center; /* Centrage des éléments pour réimaginer la disposition */
            align-items: center;
        }

        .card:hover {
            transform: translateY(-12px) scale(1.02);
            box-shadow: 0 20px 40px rgba(0, 150, 64, 0.1);
            background: #ffffff;
        }

        .card h3 {
            color: var(--primary);
            margin-bottom: 15px;
            font-size: 1.25rem;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 12px;
        }

        .card-icon {
            font-size: 2.2rem;
            background: linear-gradient(135deg, rgba(0, 150, 64, 0.05), rgba(0, 150, 64, 0.15));
            width: 75px;
            height: 75px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 22px; /* Super-ellipse (Squircle) très en vogue */
            color: var(--secondary);
            margin-bottom: 25px;
            box-shadow: inset 0 0 10px rgba(255,255,255,0.5);
        }"""
text = re.sub(card_css_old.replace('\n', '\r?\n'), card_css_new, text)

# 5. Update .features
features_css_old = r"""        \.features \{
            padding: 50px 10%;
            margin-top: -80px;
            display: grid;
            grid-template-columns: repeat\(auto-fit, minmax\(280px, 1fr\)\);
            gap: 30px;
        \}"""
features_css_new = """        .features {
            padding: 50px 10%;
            margin-top: -90px;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 40px;
            position: relative;
            z-index: 10;
        }"""
text = re.sub(features_css_old.replace('\n', '\r?\n'), features_css_new, text)

# 6. Make sections rounder and floating
demo_ai_tuto_css_old = r"""        /\* Demo Section \*/.*?\.tuto-section \{
            padding: 80px 10%;
            background: #fdfdfd;
        \}
        
        \.tuto-section \{
            background: white;
        \}"""
demo_ai_tuto_css_new = """        /* Demo Section */
        .demo-section {
            padding: 100px 5%;
            background: #f4f7f6; /* Gris très doux et moderne */
            text-align: center;
            border-radius: 40px; /* Grosses courbes pour les rubriques */
            margin: 40px 2%; /* Les sections "flottent" au lieu de toucher les bords de l'écran */
            box-shadow: 0 10px 30px rgba(0,0,0,0.02);
        }

        .demo-container {
            background: #000;
            width: 100%;
            max-width: 1000px;
            height: 500px;
            margin: 40px auto 0;
            border-radius: 20px;
            border: 5px solid white; /* Cadre blanc très moderne style Apple */
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.2);
            position: relative;
            overflow: hidden;
        }

        /* AI Section */
        .ai-section {
            background: linear-gradient(135deg, #1a252f 0%, #11181f 100%);
            color: white;
            padding: 100px 8%;
            display: flex;
            align-items: center;
            gap: 60px;
            flex-wrap: wrap;
            position: relative;
            overflow: hidden;
            border-radius: 40px;
            margin: 40px 2%;
            box-shadow: 0 20px 50px rgba(0,0,0,0.3);
        }

        .ai-section::before {
            content: '';
            position: absolute;
            top: -100px;
            right: -100px;
            width: 400px;
            height: 400px;
            background: rgba(255, 255, 255, 0.03);
            border-radius: 50%;
            z-index: 0;
        }

        .ai-content {
            flex: 1;
            min-width: 350px;
            z-index: 1;
        }

        .ai-visual {
            flex: 1;
            text-align: center;
            font-size: 8rem;
            animation: float 4s ease-in-out infinite;
            text-shadow: 0 0 50px rgba(0, 150, 64, 0.3);
            filter: drop-shadow(0 10px 20px rgba(0,0,0,0.4)); /* Plus de profondeur */
        }

        @keyframes float {
            0% { transform: translateY(0px) rotate(0deg); }
            50% { transform: translateY(-30px) rotate(5deg); }
            100% { transform: translateY(0px) rotate(0deg); }
        }

        /* Carousel Styles */
        .carousel-track {
            display: flex;
            transition: transform 0.6s cubic-bezier(0.25, 1, 0.5, 1); /* Glissement plus soft */
            height: 100%;
            width: 100%;
        }

        .carousel-slide {
            flex: 0 0 100%;
            min-width: 0;
            height: 100%;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .carousel-slide img {
            width: 100%;
            height: 100%;
            object-fit: contain;
        }

        .carousel-btn {
            position: absolute;
            top: 50%;
            transform: translateY(-50%);
            background: rgba(255, 255, 255, 0.3);
            backdrop-filter: blur(5px);
            color: white;
            border: none;
            font-size: 1.5rem;
            width: 50px;
            height: 50px;
            cursor: pointer;
            z-index: 10;
            border-radius: 50%;
            transition: all 0.3s;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        }

        .carousel-btn:hover {
            background: white;
            color: var(--primary);
            transform: translateY(-50%) scale(1.1);
        }

        .prev-btn { left: 20px; }
        .next-btn { right: 20px; }

        .carousel-dots {
            position: absolute;
            bottom: 25px;
            left: 50%;
            transform: translateX(-50%);
            display: flex;
            gap: 12px;
            z-index: 10;
            background: rgba(0,0,0,0.4);
            padding: 8px 15px;
            border-radius: 30px;
            backdrop-filter: blur(5px);
        }

        .dot {
            width: 10px;
            height: 10px;
            background: rgba(255, 255, 255, 0.5);
            border-radius: 50%;
            cursor: pointer;
            transition: all 0.3s;
        }

        .dot.active {
            background: white;
            transform: scale(1.4);
            box-shadow: 0 0 10px rgba(255, 255, 255, 0.8);
        }

        /* Formulaire & Tuto */
        .section-title {
            text-align: center;
            margin-bottom: 50px;
            color: var(--primary);
            font-size: 2.2rem;
            font-weight: 800;
        }

        .feedback-section, .tuto-section {
            padding: 80px 8%;
            background: #ffffff;
            border-radius: 40px;
            margin: 40px 2%;
            box-shadow: 0 10px 40px rgba(0,0,0,0.03);
        }"""
text = re.sub(demo_ai_tuto_css_old.replace('\n', '\r?\n'), demo_ai_tuto_css_new, text, flags=re.DOTALL)

with codecs.open(file_path, 'w', 'utf-8') as f:
    f.write(text)

print("Replacement done!")
