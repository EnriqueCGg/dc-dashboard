variable "aws_region" {
  default = "us-east-1"
}

variable "vpc_id" {
  description = "ID de la VPC por defecto"
  type        = string
  default     = "vpc-xxxxxxxx" # Reemplaza con tu VPC ID de la consola de AWS
}