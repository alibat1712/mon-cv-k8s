#data "aws_ami" "rhel" {
#  most_recent = true
#  owners      = ["309956199498"]
#
#  filter {
#    name   = "name"
#    values = ["RHEL-9.*_HVM-*-x86_64-*-GP3"]
#  }
#
#  filter {
#    name   = "virtualization-type"
#    values = ["hvm"]
#  }
#
#  filter {
#    name   = "root-device-type"
#    values = ["ebs"]
#  }
#}

#Récupération de l'image d'ubuntu
data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"]

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd-gp3/ubuntu-noble-24.04-amd64-server-*"]
  }
}

# Enregistre ma clé publique SSH sur AWS
resource "aws_key_pair" "deployer" {
  key_name   = "cv-abt-k8s-key"
  public_key = file(var.public_key_path)
}

# Security group
resource "aws_security_group" "k3s_sg" {
  name        = "cv-abt-k3s-sg"
  description = "Autorise HTTP/HTTPS public et SSH/K8s uniquement depuis mon IP"

  ingress {
    description = "SSH"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.my_ip]
  }

  ingress {
    description = "API Kubernetes"
    from_port   = 6443
    to_port     = 6443
    protocol    = "tcp"
    cidr_blocks = [var.my_ip]
  }

  ingress {
    description = "HTTP public"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    description = "HTTPS public"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# Instance EC2 qui héberge k3s
resource "aws_instance" "k3s_node" {
  ami                    = data.aws_ami.ubuntu.id
  instance_type          = var.instance_type
  key_name               = aws_key_pair.deployer.key_name
  vpc_security_group_ids = [aws_security_group.k3s_sg.id]
  root_block_device {
    volume_size = 20
  }

  tags = {
    Name = "cv-abt-k3s-node"
  }
}

# Ajout d'une Elastic IP
resource "aws_eip" "k3s_eip" {
  instance = aws_instance.k3s_node.id
  domain   = "vpc"

  tags = {
    Name = "cv-abt-k3s-eip"
  }
}

