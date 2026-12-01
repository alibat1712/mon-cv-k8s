#output "instance_public_ip" {
#  description = "Adresse IP publique du serveur k3s"
#  value       = aws_instance.k3s_node.public_ip
#}
#
#output "ssh_command" {
#  description = "Commande pour se connecter en SSH"
#  value       = "ssh -i ~/.ssh/mon-cv-k8s ubuntu@${aws_instance.k3s_node.public_ip}"
#}

output "instance_public_ip" {
  description = "Adresse Elastic IP publique fixe du serveur k3s"
  value       = aws_eip.k3s_eip.public_ip
}

output "ssh_command" {
  description = "Commande pour se connecter en SSH"
  value       = "ssh -i ~/.ssh/mon-cv-k8s ubuntu@${aws_eip.k3s_eip.public_ip}"
}