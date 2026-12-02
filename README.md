# Mon CV Web Cloud Native: avec AWS, Terraform, Ansible & Kubernetes (k3s, version lightweigh)

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-GHCR-2496ED?logo=docker&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-IaC-7B42BC?logo=terraform&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-Automation-EE0000?logo=ansible&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-k3s-326CE5?logo=kubernetes&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-EC2%20%7C%20EIP-232F3E?logo=amazonwebservices&logoColor=white)

Application web développée en Python (**Flask**) exposant mon CV, conteneurisée avec **Docker** et déployée en **HTTPS** sur un cluster Kubernetes (**k3s**) provisionné et configuré automatiquement sur **AWS** avec **Terraform** et **Ansible**.

---

## Architecture & Flux Réseau

```mermaid
flowchart LR
    User(["Visiteur HTTPS"]) -->|"Résolution DNS A"| OVH["OVHcloud DNS<br/>aliounebadarathiam.dev"]
    OVH -->|"Elastic IP fixe"| SG["AWS Security Group<br/>80 / 443 publics<br/>22 / 6443 IP admin"]
    SG --> Traefik["Ingress Controller Traefik<br/>Redirection HTTPS + Let's Encrypt"]
    Traefik --> Svc["Service ClusterIP<br/>Port 80 -> 5000"]
    Svc --> Pod1["Pod 1 : Flask + Gunicorn"]
    Svc --> Pod2["Pod 2 : Flask + Gunicorn"]
```

### Choix techniques
| Couche | Technologie | Rôle & Justification |
| :--- | :--- | :--- |
| **Application** | Python 3.11, Flask, Gunicorn | Architecture multi-pages (Jinja2), téléchargement PDF, serveur WSGI multi-workers et endpoint `/health` pour Kubernetes. |
| **Conteneurisation** | Docker, GHCR | Image légère `python:3.11-slim`, hébergement sur GitHub Container Registry. |
| **Infrastructure (IaC)** | Terraform (AWS) | Provisionnement de l'instance EC2 (Ubuntu 24.04), du Security Group, de la paire de clés SSH et d'une **Elastic IP** fixe. |
| **Configuration** | Ansible | Découverte dynamique de l'EC2 via le plugin `aws_ec2` et installation et configuration de k3s. |
| **Orchestration** | Kubernetes (k3s), Traefik | Deployment (2 réplicas),  routage Ingress. |
| **DNS** | OVHcloud | Liaison du nom de domaine personnalisé vers l'Elastic IP AWS. |

---

## Arborescence du projet

```text
mon-cv-k8s/
├── app/
│   ├── app.py                    # Serveur Flask
│   ├── requirements.txt          # Dépendances Python verrouillées (Flask, Gunicorn)
│   ├── Dockerfile                # Image Docker
│   ├── .dockerignore             # Exclusions Docker
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css         # Feuille de style CSS
│   │   ├── files/
│   │   │   └── CV.pdf            # Version PDF téléchargeable du CV
│   │   ├── img/
│   │   │   └── photo.jpg         # Photo de profil
│   │   └── js/
│   │       └── main.js           # Scripts front-end
│   └── templates/
│       ├── base.html             # Layout commun (contient les données du CV dans des dictionnaires avec Jinja2)
│       ├── bio.html              # Page de présentation / biographie
│       ├── competences.html      # Page des compétences techniques
│       ├── experiences.html      # Page des expériences professionnelles
│       ├── diplomes.html         # Page des formations et diplômes
│       └── contact.html          # Page de contact (en cours: à revoir pour envoi d'email)
├── terraform/
│   ├── provider.tf               # Configuration du provider AWS
│   ├── variables.tf              # Variables d'infrastructure (région, instance, IP)
│   ├── main.tf                   # EC2, Security Group, Key Pair, Elastic IP
│   ├── outputs.tf                # Exposition de l'Elastic IP et commande SSH
│   └── .terraform.lock.hcl       # Verrouillage des versions de providers
├── ansible/
│   ├── inventory.aws_ec2.yml     # Inventaire dynamique AWS EC2
│   └── install_k3s.yml           # Playbook d'installation et de configuration de k3s
├── k8s/
│   ├── deployment.yaml           # Déploiement (2 replicas)
│   ├── service.yaml              # Service interne ClusterIP
│   ├── traefik-config.yaml       # Configuration Let's Encrypt Traefik & redirection HTTPS
│   └── ingress.yaml              # Routage HTTP/HTTPS vers l'application depuis Internet
├── .gitignore
└── README.md
```

---

## Prérequis

- **Compte AWS** avec un utilisateur IAM  (`aws configure`) et une paire de clés SSH locale (`~/.ssh/mon-cv-k8s`).
- **Outils installés en local :** Git, Docker, Terraform (`>= 1.5.0`), Ansible (avec collection `amazon.aws` et `boto3` et`botocore`), `kubectl`.
- **Nom de domaine** configuré chez OVHcloud.

---

## Guide de déploiement

### 1. Construction et publication de l'image Docker (GHCR)
```bash
docker build -t ghcr.io/alibat1712/cv-abt:v1.3 ./app
echo "<MON_TOKEN_GHCR>" | docker login ghcr.io -u alibat1712 --password-stdin
docker tag cv-abt:1.3 ghcr.io/alibat1712/cv-abt:1.3
docker push ghcr.io/alibat1712/cv-abt:v1.1
```

### 2. Provisionning de l'infrastructure AWS avec Terraform
Renseignement de mon adresse IP publique dans `terraform/terraform.tfvars` :
```bash
echo "my_ip = \"$(curl -s ifconfig.me)/32\"" > terraform/terraform.tfvars
```
Déploiement de l'instance EC2, le pare-feu et l'Elastic IP :
```bash
cd terraform
terraform init
terraform plan
terraform apply
cd ..
```
Récupération de l'**Elastic IP** affichée dans l'output `instance_public_ip`.

### 3. Installation de Kubernetes (k3s) avec Ansible
Vérification de la découverte de l'instance via l'inventaire dynamique puis exécute le playbook :
```bash
ansible-inventory -i ansible/inventory.aws_ec2.yml --graph
ansible-playbook -i ansible/inventory.aws_ec2.yml ansible/install_k3s.yml
```

### 4. Mise à jour du `kubeconfig` copié via ansible et déploiement de l'application
Mise à jour du fichier de configuration du cluster en local en remplaçant `127.0.0.1` par l'Elastic IP :
```bash
sed -i 's/127.0.0.1/<MON_ELASTIC_IP>/g' ./kubeconfig
chmod 600 ./kubeconfig
export KUBECONFIG=$(pwd)/kubeconfig
```
Applique des manifestes Kubernetes :
```bash
kubectl apply -f k8s/
kubectl rollout status deployment/cv-abt
kubectl get pods,svc,ingress
```
L'application est accessible en HTTPS sur `https://aliounebadarathiam.dev`.

---
