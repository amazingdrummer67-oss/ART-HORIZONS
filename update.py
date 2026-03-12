import codecs
import re

file_path = r'c:\Users\enzo.lorne\Documents\DEV_SIG\table_recap\SITE WEB ARTHORIZONS\index.html'

with codecs.open(file_path, 'r', 'utf-8') as f:
    text = f.read()

# 1. Replace btn-download css
btn_css_old = r"""        \.btn-download \{
            background: var\(--secondary\);
            color: white;
            padding: 10px 20px;
            border-radius: 50px;
            text-decoration: none;
            font-weight: bold;
            transition: 0.3s;
        \}

        \.btn-download:hover \{
            background: #007A33; /\* Un vert un peu plus sombre au hover \*/
            transform: translateY\(-2px\);
            box-shadow: 0 5px 15px rgba\(0, 150, 64, 0.4\);
        \}"""

btn_css_new = """        .btn-download {
            background: var(--secondary);
            color: white;
            padding: 12px 24px;
            border-radius: 8px; /* Factorisation : carre adouci plus moderne */
            text-decoration: none;
            font-weight: 600;
            letter-spacing: 0.5px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            transition: all 0.3s ease;
        }

        .btn-download:hover {
            background: #007A33;
            transform: translateY(-3px);
            box-shadow: 0 8px 15px rgba(0, 150, 64, 0.3);
        }"""
text = re.sub(btn_css_old.replace('\n', '\r?\n'), btn_css_new, text)

# 2. Replace buttons in header
header_btn_old = r"""<a href="#features" style="padding: 15px 40px; color: white; border: 2px solid rgba\(255,255,255,0.3\); border-radius: 50px; text-decoration: none; font-weight: bold; transition:0.3s">En savoir plus</a>"""
header_btn_new = """<a href="#features" style="padding: 15px 40px; color: white; border: 2px solid rgba(255,255,255,0.3); border-radius: 8px; text-decoration: none; font-weight: bold; transition:0.3s">En savoir plus</a>"""
text = re.sub(header_btn_old, header_btn_new, text)


# 2b. Replace .card css
card_css_old = r"""        \.card \{
            background: white;
            padding: 35px;
            border-radius: 15px;
            box-shadow: 0 15px 35px rgba\(0, 0, 0, 0\.08\);
            transition: 0\.3s;
            border-top: 5px solid var\(--secondary\);
            position: relative;
            overflow: hidden;
        \}

        \.card:hover \{
            transform: translateY\(-10px\);
        \}

        \.card h3 \{
            color: var\(--primary\);
            margin-bottom: 15px;
            font-size: 1\.3rem;
            display: flex;
            align-items: center;
            gap: 10px;
        \}

        \.card-icon \{
            font-size: 2rem;
            background: var\(--light\);
            width: 60px;
            height: 60px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 50%;
            color: var\(--secondary\);
            margin-bottom: 20px;
        \}"""

card_css_new = """        .card {
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.05);
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275); 
            border: 1px solid rgba(0, 0, 0, 0.05);
            border-left: 5px solid var(--secondary);
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        .card:hover {
            transform: translateY(-8px) scale(1.02);
            box-shadow: 0 15px 30px rgba(0, 0, 0, 0.1);
        }

        .card h3 {
            color: var(--primary);
            margin-bottom: 15px;
            font-size: 1.2rem;
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .card-icon {
            font-size: 1.8rem;
            background: rgba(0, 150, 64, 0.1);
            width: 50px;
            height: 50px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 10px;
            color: var(--secondary);
            margin-bottom: 15px;
        }"""
text = re.sub(card_css_old.replace('\n', '\r?\n'), card_css_new, text)

# 3. Replace features section
features_old = r"""<section class="features" id="features">.*?</section>"""
features_new = """<section class="features" id="features">
        <div class="card">
            <div class="card-icon">📋</div>
            <h3>Listing MOE Terrassement</h3>
            <p>Liste automatiquement et efficacement des prélèvements réalisés en MOE Terrassement (suite à une acquisition QFIELD).</p>
        </div>

        <div class="card">
            <div class="card-icon">🔗</div>
            <h3>Connexion Spatiale</h3>
            <p>Associe intelligemment les résultats d'analyses à vos entités géographiques de manière transparente.</p>
        </div>

        <div class="card">
            <div class="card-icon">🕸️</div>
            <h3>Graphiques Radar</h3>
            <p>Génération de puissants graphiques Radar pour visualiser et comparer les multi-paramètres d'analyses.</p>
        </div>

        <div class="card">
            <div class="card-icon">📈</div>
            <h3>Graphiques Lignes</h3>
            <p>Réalisation de graphiques lignes dynamiques pour observer l'évolution temporelle et la répartition.</p>
        </div>

        <div class="card">
            <div class="card-icon">🏷️</div>
            <h3>Aide aux Étiquettes</h3>
            <p>Assistance automatisée pour placer et formater intelligemment vos étiquettes sur vos rendus SIG.</p>
        </div>

        <div class="card">
            <div class="card-icon">🌐</div>
            <h3>Ressources Utiles</h3>
            <p>Connexion rapide aux plateformes indispensables : BRGM, Géoportail, et tutoriels QFIELD ciblés.</p>
        </div>

        <div class="card">
            <div class="card-icon">💻</div>
            <h3>Interface Dédiée</h3>
            <p>Site internet compagnon pour accéder à la notice du logiciel, aux tutoriels et déposer des tickets d'assistance (remontées informatiques).</p>
        </div>

        <div class="card">
            <div class="card-icon">📥</div>
            <h3>Téléchargement Auto</h3>
            <p>Téléchargement synchronisé des données de terrain ARTELIA (formulaires, mises en page) sur un SIG de projet pour le terrain.</p>
        </div>
    </section>"""
text = re.sub(features_old, features_new, text, flags=re.DOTALL)

with codecs.open(file_path, 'w', 'utf-8') as f:
    f.write(text)

print("Replacement done!")
