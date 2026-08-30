terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = { source = "hashicorp/aws", version = "~> 5.0" }
  }
}
resource "aws_vpc" "aegis_vpc" {
  cidr_block = var.vpc_cidr
  tags       = { Name = "aegis-vpc-${var.environment}" }
}
