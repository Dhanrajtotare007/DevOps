### linux troubleshoot.....


Q. whats configuration and type of your prod machine or vm..?

Cloud	 VM instance type	 vCPUs	  RAM	             Disk
GCP	     n2-custom-8-16384	   8	      16 GiB	            512 GB SSD
Azure	 Standard_F8s_v2	   8	      16 GiB	            512 GiB SSD
AWS	     c6i.2xlarge	       8	      16 GiB	            512 GiB  gp3 EBS


Specification	                    Recommendation
CPU	                                8 vCPUs
RAM	                                16 GiB
Disk	                            100–512 GiB SSD, depending on application needs
OS	Ubuntu Server                   24.04 LTS
Number of VMs	                    Minimum 2 application VMs
Load balancing	                    Application Load Balancer
Auto Scaling	                    Enabled
Database	                        Managed MySQL/PostgreSQL
Monitoring	                        CloudWatch / Prometheus / Grafana

----- write cli command to create vm....?