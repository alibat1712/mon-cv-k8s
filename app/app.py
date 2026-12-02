import os
from flask import (
    Flask,
    render_template,
    request,
    flash,
    redirect,
    url_for,
    send_from_directory,
    abort,
    jsonify,
)

app = Flask(__name__)
app.secret_key = "changez-moi-en-production"

CV_DATA = {
    "identite": {
        "nom": "Alioune Badara THIAM",
        "titre": "Ingénieur Production IT",
        "accroche": "Passionné par l'automatisation et intéressé par devenir un expert DevOps.",
        "bio": [
            {
                "text": "J'ai un Master 2 en Informatique dans la spécialité Systèmes d'Informations Répartis."
            },
            {
                "text": "Je cumule une expérience d'un peu plus de 15 années dans la production bancaire."
            },
            {
                "text": "J’ai travaillé pour de grands groupes bancaires que sont notamment la Société Générale (Sénégal, Côte d'Ivoire) et la BNP Paribas (France)."
            },
            {
                "text": "J’ai contribué dans plusieurs projets de migration CBS en tant que responsable de chantiers techniques (mise en place de socle technique, intégration applicative, automatisation, ...)."
            },
            {
                "text": "J’ai un bon niveau de communication (orale et rédactionnelle) en anglais technique, suffisant pour me permettre d’échanger avec des équipes anglophones dans le cadre de meeting, de handover, pour rédiger des documents techniques et lors de la résolution d’incidents."
            },
            {
                "text": "Je m'oriente de plus en plus vers le DevOps avec comme ambition de devenir un expert DevOps sur la partie Automation."
            },
            {
                "text": "Le présent site a été développé avec un framework Python (Flask) et s'appuie sur une stack comprenant : Ansible, Terraform, Kubernetes et AWS."
            },
            {
                "text": "Le code associé est présent au niveau du dépôt GitHub dont vous pouvez suivre le lien indiqué",
                "link_text": "ici",
                "link_url": "https://github.com/alibat1712/mon-cv-k8s",
            },
        ],
        "telephone": "+33 7 86 94 33 84",
        "email": "baduthiam@gmail.com",
        "adresse": "Dammarie-Les-Lys, Île-de-France, France",
        "photo": "img/photo.jpg",
        "github": "https://github.com/alibat1712/mon-cv-k8s",
    },
    "experiences": [
        {
            "poste": "Ingénieur de Production",
            "entreprise": "ITS Services - Mission à BNP Paribas CIB",
            "periode": "2023 - 2026",
            "lieu": "Paris, France",
            "missions": [
                "Maintien en condition opérationnelle (MCO) des environnements de production et staging",
                "Réalisation des demandes de changements",
                "Gestion des incidents de niveau 2 et des requêtes techniques",
                "Automatisation des tâches d'exploitation via Shell scripting",
                "Préparation des environnements de staging pour déploiement des releases majeures (Dress Rehearsal)",
                "Astreintes.",
            ],
        },
        {
            "poste": "Team Lead Service Bureau Technique",
            "entreprise": "Société Générale African Business Services",
            "periode": "2019 - 2023",
            "lieu": "Abidjan, Côte d'Ivoire",
            "missions": [
                "Pilotage opérationnel du service Bureau Technique.",
                "Affectation des tickets (requêtes, changements, incidents)",
                "Participation aux tasks forces de traitement des incidents majeurs.",
                "Maintien des outils techniques d’exploitabilité.",
                "Validation des changements techniques mineurs.",
                "Validation des changements techniques majeurs durant les CAB.",
                "Supervision des activités des ingénieurs de production.",
                "Coaching et montée en compétences des ingénieurs de production.",
                "Déclinaison des objectifs, staffing des ressources et pilotage du budget.",
            ],
        },
        {
            "poste": "Team Lead Service Bureau Technique",
            "entreprise": "Société Générale Centre de Services Mutualisés / Systèmes d’informations",
            "periode": "2018 - 2019",
            "lieu": "Dakar, Sénégal",
            "missions": [
                "Pilotage opérationnel du service Bureau Technique.",
                "Affectation des tickets (requêtes, changements, incidents)",
                "Participation aux tasks forces de traitement des incidents majeurs.",
                "Maintien des outils techniques d’exploitabilité.",
                "Validation des changements techniques mineurs.",
                "Validation des changements techniques majeurs durant les CAB.",
                "Supervision des activités des ingénieurs de production.",
                "Coaching et montée en compétences des ingénieurs de production.",
                "Déclinaison des objectifs, staffing des ressources et pilotage du budget.",
            ],
        },
        {
            "poste": "Ingénieur de Production",
            "entreprise": "Société Générale Centre de Services Mutualisés / Systèmes d’informations",
            "periode": "2012 - 2018",
            "lieu": "Dakar, Sénégal",
            "missions": [
                "Dans le cadre des activités courantes (RUN) :",
                "Traitement des requêtes, incidents, changements et problèmes applicatifs (N2).",
                "Traitement des requêtes, incidents, changements et problèmes bases de données et systèmes (N2).",
                "Automatisation du plan batch (via script shell et ordonnancement Control-M).",
                "Supervision applicative et infra : prise en charge et traitement des alertes techniques.",
                "Maintien en condition opérationnelle des environnements de production.",
                "Livraison des changements applicatifs mineurs et majeurs au sein des environnements de production.",
                "Dans le cadre des activités projets (BUILD & TEST) :",
                "Mise en place des environnements techniques CBS (socle infra, binaires applicatives, données, plan batch Control-M).",
                "Rafraichissement des données des bases de tests (restauration depuis la production).",
                "Automatisation du plan batch.",
                "Rédaction des dossiers d’exploitation et formation des exploitants.",
                "Traitement des incidents techniques sur les environnements de tests.",
                "Maintien en condition opérationnelle des environnements de production.",
            ],
        },
        {
            "poste": "Pilote d’exploitation",
            "entreprise": "Société Générale Centre de Services Mutualisés / Systèmes d’informations",
            "periode": "2010 - 2012",
            "lieu": "Dakar, Sénégal",
            "missions": [
                "Lancement et surveillance des traitements batch (Fin de journée, Fin de mois, Apurements de données)",
                "Optimisation des traitements batch en relation avec les équipes N2 et les éditeurs",
                "Fourniture des éditions liés aux traitements planifiées aux filiales",
                "Support technique N1 aux utilisateurs (incidents, demandes courantes)",
            ],
        },
    ],
    "diplomes": [
        {
            "intitule": "Master 2 en Systèmes d’informations répartis",
            "organisme": "Université Cheikh Anta DIOP de Dakar",
            "annee": "2009",
            "type": "Diplôme",
            "lien": None,
        },
        {
            "intitule": "Licence en Systèmes d’informations répartis",
            "organisme": "Université Cheikh Anta DIOP de Dakar",
            "annee": "2007",
            "type": "Diplôme",
            "lien": None,
        },
        {
            "intitule": "Diplôme Universitaire de Technologie en Génie informatique",
            "organisme": "Ecole Supérieure Polytechnique de Dakar",
            "annee": "2026",
            "type": "Diplôme",
            "lien": None,
        },
        {
            "intitule": "Baccalauréat Scientifique",
            "organisme": "Lycée El Hadj Malick SY de Thiès",
            "annee": "2004",
            "type": "Diplôme",
            "lien": None,
        },
        {
            "intitule": "HashiCorp Certified: Terraform Associate 004",
            "organisme": "HashiCorp",
            "annee": "2026",
            "type": "Certification",
            "lien": "https://www.credly.com/badges/d054a9d8-260f-4d75-8735-8f4e7c38b404/public_url",
        },
        {
            "intitule": "AWS Cloud Practitionner",
            "organisme": "Amazon Web Services",
            "annee": "2021",
            "type": "Certification",
            "lien": "https://www.credly.com/badges/886ea96a-6bc7-4b4a-8fe3-6359ae25aabd/public_url",
        },
        {
            "intitule": "Python for Data Science and AI",
            "organisme": "IBM & Coursera",
            "annee": "2020",
            "type": "Certification",
            "lien": "https://www.credly.com/badges/47745cc5-4a03-493b-a468-13610f6fb53d/linked_in_profile",
        },
        {
            "intitule": "Chatbot Building Essentials",
            "organisme": "IBM & Coursera",
            "annee": "2020",
            "type": "Certification",
            "lien": "https://www.credly.com/badges/6b8f8e1f-5172-49e7-a2fb-279a1014e605/linked_in_profile",
        },
        {
            "intitule": "IBM Applied AI Professional Certificate",
            "organisme": "IBM & Coursera",
            "annee": "2020",
            "type": "Certification",
            "lien": "https://www.credly.com/badges/06c6ce13-23f4-49e1-98c3-add25e7a3eec?source=linked_in_profile",
        },
        {
            "intitule": "Kubernetes Administrator with Practice Tests",
            "organisme": "UDEMY",
            "annee": "2026",
            "type": "Formation non certifiante",
        },
        {
            "intitule": "Ansible : Initiation",
            "organisme": "DAWAN Education - FRANCE",
            "annee": "2024",
            "type": "Formation non certifiante",
        },
        {
            "intitule": "Oracle 12c Database Administration",
            "organisme": "SOCITECH - Côte d'Ivoire",
            "annee": "2022",
            "type": "Formation non certifiante",
        },
        {
            "intitule": "Gestion du temps et des priorités",
            "organisme": "Cabinet FOCUS - Côte d'Ivoire",
            "annee": "2021",
            "type": "Formation non certifiante",
        },
        {
            "intitule": "Management de proximité",
            "organisme": "Cabinet FOCUS - Côte d'Ivoire",
            "annee": "2020",
            "type": "Formation non certifiante",
        },
        {
            "intitule": "Administration de base de données Informix 11.7",
            "organisme": "Aequasys - Rwanda",
            "annee": "2017",
            "type": "Formation non certifiante",
        },
    ],
    "competences": {
        "Langage de scripting": [
            {"nom": "Korn Shell", "niveau": 95},
            {"nom": "Bash", "niveau": 90},
            {"nom": "Python", "niveau": 80},
        ],
        "Systèmes d'exploitation": [
            {"nom": "Linux (RHEL, Ubuntu)", "niveau": 90},
            {"nom": "Windows Server", "niveau": 80},
            {"nom": "AIX", "niveau": 75},
        ],
        "Bases de données": [
            {"nom": "Oracle", "niveau": 75},
            {"nom": "Informix", "niveau": 75},
            {"nom": "MySQL", "niveau": 75},
            {"nom": "Langage SQL", "niveau": 85},
        ],
        "Ordonnanceur": [
            {"nom": "Control-M", "niveau": 75},
            {"nom": "Autosys", "niveau": 75},
        ],
        "Serveurs Web, Serveur d'application et Outils Middleware": [
            {"nom": "Apache HTTPD", "niveau": 75},
            {"nom": "Tomcat", "niveau": 75},
            {"nom": "Axway Transfer CFT", "niveau": 80},
            {"nom": "Websphere Application Server", "niveau": 70},
            {"nom": "MQ Series", "niveau": 70},
            {"nom": "Netbackup", "niveau": 75},
        ],
        "Sécurité": [
            {"nom": "Gestion des clés GPG", "niveau": 80},
            {"nom": "Certificats SSL/TLS", "niveau": 55},
        ],
        "Cloud": [
            {"nom": "AWS", "niveau": 70},
        ],
        "Outils DevOps": [
            {"nom": "Terraform", "niveau": 85},
            {"nom": "Ansible", "niveau": 55},
            {"nom": "Kubernetes", "niveau": 55},
            {"nom": "Jenkins", "niveau": 60},
            {"nom": "Git - GitHub - BitBucket", "niveau": 60},
        ],
        "Développement": [
            {"nom": "Python / Flask", "niveau": 70},
            {"nom": "HTML / CSS / JavaScript", "niveau": 80},
        ],
        "Outils de travail et ITSM": [
            {"nom": "Putty, Winscp, VS Code, Royal TS", "niveau": 80},
            {"nom": "Service Now", "niveau": 80},
            {"nom": "Jira", "niveau": 75},
            {"nom": "ITIL", "niveau": 80},
        ],
        "Intelligence Artificielle": [
            {"nom": "Chatbot building with IBM Watson", "niveau": 65},
            {"nom": "Simple Neural Network with Python", "niveau": 65},
        ],
    },
}


@app.route("/")
def bio():
    return render_template("bio.html", identite=CV_DATA["identite"])


@app.route("/experiences")
def experiences():
    return render_template(
        "experiences.html",
        experiences=CV_DATA["experiences"],
        identite=CV_DATA["identite"],
    )


@app.route("/diplomes")
def diplomes():
    return render_template(
        "diplomes.html", diplomes=CV_DATA["diplomes"], identite=CV_DATA["identite"]
    )


@app.route("/competences")
def competences():
    return render_template(
        "competences.html",
        competences=CV_DATA["competences"],
        identite=CV_DATA["identite"],
    )


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        nom = request.form.get("nom", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not nom or not email or not message:
            flash("Veuillez remplir tous les champs obligatoires.", "danger")
        else:
            # Ici, vous pourrez brancher un envoi d'email (SMTP, Flask-Mail, etc.)
            flash(f"Merci {nom}, votre message a bien été enregistré.", "success")
            return redirect(url_for("contact"))

    return render_template("contact.html", identite=CV_DATA["identite"])


@app.route("/telecharger-cv")
def telecharger_cv():
    dossier_files = os.path.join(app.root_path, "static", "files")
    nom_fichier = "CV.pdf"

    if not os.path.exists(os.path.join(dossier_files, nom_fichier)):
        abort(404)

    nom_propre = CV_DATA["identite"]["nom"].replace(" ", "_")
    return send_from_directory(
        directory=dossier_files,
        path=nom_fichier,
        as_attachment=True,
        download_name=f"CV_{nom_propre}.pdf",
    )


@app.route("/health")
def health():
    return jsonify(status="ok"), 200


if __name__ == "__main__":
    app.run(debug=True)
