# Module 1 Homework: Docker & SQL

In this homework we'll prepare the environment and practice
Docker and SQL

When submitting your homework, you will also need to include
a link to your GitHub repository or other public code-hosting
site.

This repository should contain the code for solving the homework.

When your solution has SQL or shell commands and not code
(e.g. python files) file format, include them directly in
the README file of your repository.



## Question 1. Understanding Docker images

Run docker with the `python:3.13` image. Use an entrypoint `bash` to interact with the container.

What's the version of `pip` in the image?
```bash
docker run -it --rm --entrypoint bash python:3.13
```
Answers:
pip 25.3 

## Question 2. Understanding Docker networking and docker-compose

Given the following `docker-compose.yaml`, what is the `hostname` and `port` that pgadmin should use to connect to the postgres database?

```yaml
services:
  db:
    container_name: postgres
    image: postgres:17-alpine
    environment:
      POSTGRES_USER: 'postgres'
      POSTGRES_PASSWORD: 'postgres'
      POSTGRES_DB: 'ny_taxi'
    ports:
      - '5433:5432'
    volumes:
      - vol-pgdata:/var/lib/postgresql/data

  pgadmin:
    container_name: pgadmin
    image: dpage/pgadmin4:latest
    environment:
      PGADMIN_DEFAULT_EMAIL: "pgadmin@pgadmin.com"
      PGADMIN_DEFAULT_PASSWORD: "pgadmin"
    ports:
      - "8080:80"
    volumes:
      - vol-pgadmin_data:/var/lib/pgadmin

volumes:
  vol-pgdata:
    name: vol-pgdata
  vol-pgadmin_data:
    name: vol-pgadmin_data
```

Answers:
- postgres:5432


## Question 3. Counting short trips

For the trips in November 2025 (lpep_pickup_datetime between '2025-11-01' and '2025-12-01', exclusive of the upper bound), how many trips had a `trip_distance` of less than or equal to 1 mile?
```sql
SELECT count(*) AS cantidad_viajes
FROM green_taxi_trips
WHERE lpep_pickup_datetime >= DATE '2025-11-01'
  AND lpep_pickup_datetime <  DATE '2025-12-01'
  AND trip_distance <= 1;
```  
Answers:
- 8007


## Question 4. Longest trip for each day

Which was the pick up day with the longest trip distance? Only consider trips with `trip_distance` less than 100 miles (to exclude data errors).

Use the pick up time for your calculations.


```sql
SELECT SUM(trip_distance) as suma_distancia_por_dia, DATE(lpep_pickup_datetime) AS fecha 
FROM green_taxi_trips
WHERE trip_distance <100
GROUP BY  DATE(lpep_pickup_datetime)
ORDER BY suma_distancia_por_dia DESC
LIMIT 1;
```  
Answers:
- 2025-11-20


## Question 5. Biggest pickup zone

Which was the pickup zone with the largest `total_amount` (sum of all trips) on November 18th, 2025?

```sql
SELECT
  z."Zone",
  SUM(t.total_amount) AS monto_total_cobrado
FROM green_taxi_trips t
INNER JOIN zones z
  ON t."PULocationID" = z."LocationID"
WHERE DATE(t.lpep_pickup_datetime) = DATE '2025-11-18'
GROUP BY z."Zone"
ORDER BY monto_total_cobrado DESC
LIMIT 1;
```  
Answers:
- East Harlem North


## Question 6. Largest tip

For the passengers picked up in the zone named "East Harlem North" in November 2025, which was the drop off zone that had the largest tip?

Note: it's `tip` , not `trip`. We need the name of the zone, not the ID.

```sql
SELECT
  z_do."Zone" AS zone_entrega,
  MAX(t.tip_amount) AS max_tip
FROM green_taxi_trips t
JOIN zones z_pu
  ON t."PULocationID" = z_pu."LocationID"
JOIN zones z_do
  ON t."DOLocationID" = z_do."LocationID"
WHERE z_pu."Zone" = 'East Harlem North'
  AND t.lpep_pickup_datetime >= DATE '2025-11-01'
  AND t.lpep_pickup_datetime <  DATE '2025-12-01'
GROUP BY z_do."Zone"
ORDER BY max_tip DESC
LIMIT 1;
```

Answers:
- Yorkville West



## Terraform

In this section homework we'll prepare the environment by creating resources in GCP with Terraform.

In your VM on GCP/Laptop/GitHub Codespace install Terraform.
Copy the files from the course repo
[here](../../../01-docker-terraform/terraform/terraform) to your VM/Laptop/GitHub Codespace.

Modify the files as necessary to create a GCP Bucket and Big Query Dataset.
```yaml
terraform {
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "4.51.0"
    }
  }
}

provider "google" {
  # Credentials only needs to be set if you do not have the GOOGLE_APPLICATION_CREDENTIALS set
  credentials = ""
  project     = ""
  region      = ""
}


resource "google_storage_bucket" "data-lake-bucket" {
  name     = ""
  location = ""

  # Optional, but recommended settings:
  storage_class               = "STANDARD"
  uniform_bucket_level_access = true

  versioning {
    enabled = true
  }

  lifecycle_rule {
    action {
      type = "Delete"
    }
    condition {
      age = 1 // days
    }
  }

  force_destroy = true
}


resource "google_bigquery_dataset" "demo-dataset" {
  dataset_id = ""
  project    = ""
  location   = ""
  delete_contents_on_destroy = true
}
```

## Question 7. Terraform Workflow

Which of the following sequences, respectively, describes the workflow for:
1. Downloading the provider plugins and setting up backend,
2. Generating proposed changes and auto-executing the plan
3. Remove all resources managed by terraform`

Answers:

- terraform init, terraform apply -auto-approve, terraform destroy
