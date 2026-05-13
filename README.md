# Apps (orders & products)

Two **FastAPI** microservices used as the sample application tier: **orders** and **products**. Each service has its own directory, **Dockerfile**, and optional **Poetry**-based local run.

They are designed to be built into container images and deployed with the shared Helm chart under **`platform-helm-charts/web-api-service`**, with values in **`app-deployments/`**.

## Layout

| Path | Purpose |
|------|---------|
| `orders/` | Orders service (HTTP, `/health`, optional calls to products via `PRODUCTS_API_URL`) |
| `products/` | Products service (HTTP, `/health`) |
| `.github/workflows/main.yaml` | On push to `main` / `feature/*` (excluding `terraform/*`): build Docker images and push to **Amazon ECR** |
| `.github/workflows/terraform.yaml` | On changes under `terraform/*`: Terraform fmt / init / validate / plan / apply |
| `.copier-answers.yml` | Copier template metadata (scaffolding lineage) |

Per-service READMEs may exist under `orders/` and `products/` for quickstart notes.

## Ports (sample defaults)

- **products** — typically **3001**
- **orders** — typically **3002**

Helm values in `app-deployments` should match these for probes and Services.

## Cross-service behavior

**orders** can call **products** when the **`PRODUCTS_API_URL`** environment variable is set to the products base URL (for example Kubernetes Service DNS in-cluster, or `http://localhost:3001` when developing locally).

## Building images

### Locally

```bash
cd orders    # or products
docker build -t orders:local .
```

From the **monorepo root**, the root `scripts/build-minikube-images.sh` script can build **Minikube-local** tags expected by the sample Argo values.

### CI (GitHub Actions)

`main.yaml` uses:

- **Region:** `ap-south-1`
- **Registry host:** `secrets.AWS_ECR_HOST` (full registry host URL)
- **Image names:** `${AWS_ECR_HOST}/microservice` + `_product` / `_order` with tag **`latest`**

Those names align with ECR repositories commonly provisioned by **`aws_ecr_terraform`** (`microservice_product`, `microservice_order`). Ensure ECR repos exist before pushes succeed.

**Secrets:** `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_ECR_HOST`.

**Region in Terraform workflow:** If you use `terraform.yaml`, define `AWS_REGION` for the `configure-aws-credentials` step (or equivalent) so plan/apply target the correct region.

## Running without Kubernetes

From each service directory (with Poetry installed):

```bash
poetry install --no-root
poetry run python src/app.py
```

Use a **virtualenv** or Poetry env; do not commit secrets—use `.env` locally and keep it out of Git if it contains credentials.

## Terraform under `apps/`

If a `terraform/` directory exists for app-specific infrastructure, the **`terraform.yaml`** workflow runs only when those files change. Keep app Terraform separate from **`rxap_infra`** (cluster/VPC) unless you intentionally colocate concerns.

## Related paths

- **`platform-helm-charts`** — Helm chart for deploying these services.
- **`app-deployments`** — Per-service Helm values and Argo CD Applications.
- **`aws_ecr_terraform`** — ECR repo definitions for CI push targets.
