terraform { required_version = ">= 1.6.0" }
provider "aws" { region = var.aws_region }
module "aegis_cluster" {
  source      = "../../modules/k8s_cluster"
  environment = "staging"
  vpc_cidr    = "10.100.0.0/16"
}
