<h1 align="center">Fabrício Lélis</h1>

<p align="center">
  <b>Cloud Engineer</b> · DevSecOps · AWS · Kubernetes · Terraform<br />
  Gothenburg, Sweden 🇸🇪 · from Campina Grande, Brazil 🇧🇷
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/fabriciolelis"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://fabriciolelis.github.io/"><img src="https://img.shields.io/badge/Website-1D1D1F?style=for-the-badge&logo=githubpages&logoColor=white" alt="Website" /></a>
</p>

Cloud and platform engineer with 11+ years in tech, the last 5+ on cloud, DevOps and
DevSecOps. I build and run the infrastructure and CI/CD pipelines that development
teams use to release software.

My background is in hardware: ASIC design, FPGA prototyping and IP core verification.
Verification work is why I test what I build and plan for how it can fail.

---

### What I work with

| Area | Tools |
| --- | --- |
| Cloud &amp; IaC | <img src="https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white" alt="AWS" /> <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white" alt="Kubernetes" /> <img src="https://img.shields.io/badge/Terraform-7B42BC?style=flat-square&logo=terraform&logoColor=white" alt="Terraform" /> <img src="https://img.shields.io/badge/AWS_CDK-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white" alt="AWS CDK" /> <img src="https://img.shields.io/badge/Helm-0F1689?style=flat-square&logo=helm&logoColor=white" alt="Helm" /> |
| CI/CD &amp; GitOps | <img src="https://img.shields.io/badge/GitLab_CI%2FCD-FC6D26?style=flat-square&logo=gitlab&logoColor=white" alt="GitLab CI/CD" /> <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions" /> <img src="https://img.shields.io/badge/Argo_CD-EF7B4D?style=flat-square&logo=argo&logoColor=white" alt="Argo CD" /> |
| Security | <img src="https://img.shields.io/badge/HashiCorp_Vault-FFEC6E?style=flat-square&logo=vault&logoColor=black" alt="HashiCorp Vault" /> <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker" /> |
| Monitoring | <img src="https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white" alt="Prometheus" /> <img src="https://img.shields.io/badge/Alertmanager-E6522C?style=flat-square&logo=prometheus&logoColor=white" alt="Alertmanager" /> <img src="https://img.shields.io/badge/CloudWatch-FF4F8B?style=flat-square&logo=amazoncloudwatch&logoColor=white" alt="CloudWatch" /> |
| Automation | <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white" alt="Bash" /> |

Secrets in HashiCorp Vault, hardened container images and security scanning in pipelines.

---

### Open-source contributions

<!-- oss:start -->
**30 merged pull requests** to [awslabs/virtual-engineering-workbench](https://github.com/awslabs/virtual-engineering-workbench), a platform that deploys self-service engineering workbenches on AWS.

- **Deploy:** deployment into an existing VPC, a `--diff` preview of CDK changes summarised as one table, and multi-region deploy and destroy.
- **Image pipeline:** Image Builder build logs kept in S3 with a retention rule, clearer test failures, and m7i defaults that more regions offer.
- **Publishing:** shared AMIs mapped and keyed by region, an SSH key for the default workbench template, and a check that rejects a volume smaller than the AMI's root volume.
- **Platform:** runtime resource tagging, frontend Lambdas on Node.js 26, and login dialog fixes.

| Merged | Latest pull requests |
| --- | --- |
| 2026-12-10 | [fix(publishing): refuse a VolumeSize below the AMI's root volume at version creation](https://github.com/awslabs/virtual-engineering-workbench/pull/253) |
| 2026-12-10 | [fix(frontend): run the frontend Lambdas on Node.js 26](https://github.com/awslabs/virtual-engineering-workbench/pull/284) |
| 2026-12-09 | [fix(packaging): show why a recipe or component version test failed](https://github.com/awslabs/virtual-engineering-workbench/pull/255) |
| 2026-12-09 | [fix(packaging): default x86 tests and templates to m7i, which more regions offer](https://github.com/awslabs/virtual-engineering-workbench/pull/254) |
| 2026-12-09 | [fix(frontend): take the connection choice header from the translations](https://github.com/awslabs/virtual-engineering-workbench/pull/282) |

[All 30 merged PRs](https://github.com/awslabs/virtual-engineering-workbench/pulls?q=is%3Apr+is%3Amerged+author%3Afabriciolelis)

Also merged: [CloudCompare/CloudCompare](https://github.com/CloudCompare/CloudCompare/pulls?q=is%3Apr+is%3Amerged+author%3Afabriciolelis) (2 PRs: Brazilian Portuguese translation of the main window, and a main-window dialog change) and [foxglove/helm-charts #106](https://github.com/foxglove/helm-charts/pull/106) (proxy configuration for primary site templates).

In review: [awslabs/virtual-engineering-workbench #289](https://github.com/awslabs/virtual-engineering-workbench/pull/289) (fix: apply the review notes on #255, #254 and #149), [awslabs/virtual-engineering-workbench #288](https://github.com/awslabs/virtual-engineering-workbench/pull/288) (fix(packaging): clear the test failure reason on every version status write), [awslabs/virtual-engineering-workbench #287](https://github.com/awslabs/virtual-engineering-workbench/pull/287) (fix(packaging): log each component test instance id before its row is written), [hashicorp/terraform-provider-aws #51572](https://github.com/hashicorp/terraform-provider-aws/pull/51572) (`enable_tls_key_exchange_header` for `aws_lb`) and [anchore/syft #5628](https://github.com/anchore/syft/pull/5628) (detect the Rust standard library without the clang LLVM producer string).

<sub class="synced">Updated from GitHub on 2026-12-11.</sub>
<!-- oss:end -->

---

### Projects

| Project | What it does |
| --- | --- |
| [**terraform-ecs-rds-template**](https://github.com/fabriciolelis/terraform-ecs-rds-template) | AWS infrastructure for a containerized app on ECS Fargate with an RDS database |
| [**monitoring**](https://github.com/fabriciolelis/monitoring) | Monitors Docker containers with Prometheus and Alertmanager |
| [**flask-celery**](https://github.com/fabriciolelis/flask-celery) | Flask application with Celery background workers |
| [**formula-insights-api**](https://github.com/fabriciolelis/formula-insights-api) | API and data ingestion application |

<details>
<summary><b>Earlier work: hardware design and verification</b></summary>

- **Speaker verification IP core** for real-time speaker verification
  ([publication](https://www.linkedin.com/in/fabriciolelis), IP-SoC 2010)
- **Terpsicore**, a low-power MPEG-4 video decoder fabricated in 0.35 µm CMOS
  (2009)
- **eTBc**, a tool that semi-automatically generates testbenches, together with
  the VeriSC verification methodology
- **Utopia**, a 32-bit pipelined RISC processor with cache, from RTL to ASIC
- FPGA-based cartridge testers, and the UFCG–LG automation cooperation programme

</details>

---

### Certifications

AWS Fundamentals specialization (Coursera) · Building Containerized
Applications on AWS · Docker Mastery with Kubernetes + Swarm ·
EF SET English C1 Advanced

**Languages:** English (C1) · Portuguese (native)

