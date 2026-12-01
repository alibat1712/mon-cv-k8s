variable "aws_region" {
  description = "Région AWS de déploiement"
  type        = string
  default     = "eu-west-3"
}

variable "instance_type" {
  description = "Type d'instance EC2"
  type        = string
  default     = "t3.small"
}

variable "my_ip" {
  description = "Mon IP publique home"
  type        = string
}



variable "public_key_path" {
  description = "Chemin vers ma clé publique SSH"
  type        = string
  default     = "~/.ssh/mon-cv-k8s.pub"
}