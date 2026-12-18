## Input: terraform_diff
--- a/modules/reporting/main.tf
+++ b/modules/reporting/main.tf
@@ -12,7 +12,7 @@ resource "aws_db_instance" "reporting" {
-  identifier              = "reporting-db"
+  identifier              = "reporting-db-${var.env}"
   engine                  = "postgres"
   engine_version          = "15.5"
   instance_class          = "db.r6g.xlarge"
   allocated_storage       = 500
   skip_final_snapshot     = true
@@ -41,6 +41,15 @@
+resource "aws_security_group_rule" "reporting_ingress_bi" {
+  type              = "ingress"
+  from_port         = 5432
+  to_port           = 5432
+  protocol          = "tcp"
+  cidr_blocks       = ["0.0.0.0/0"]   # TODO restrict to BI vendor IPs
+  security_group_id = aws_security_group.reporting_db.id
+}
@@ -58,7 +67,7 @@ data "aws_iam_policy_document" "etl_s3" {
   statement {
-    actions   = ["s3:GetObject", "s3:PutObject"]
-    resources = ["${aws_s3_bucket.exports.arn}/*"]
+    actions   = ["s3:*"]
+    resources = ["*"]
   }
@@ -80,12 +89,0 @@
-resource "aws_s3_bucket_server_side_encryption_configuration" "exports" {
-  bucket = aws_s3_bucket.exports.id
-  rule {
-    apply_server_side_encryption_by_default {
-      sse_algorithm = "aws:kms"
-    }
-  }
-}

## Input: plan_output
  # module.reporting.aws_db_instance.reporting must be replaced
-/+ resource "aws_db_instance" "reporting" {
      ~ identifier = "reporting-db" -> "reporting-db-prod" # forces replacement
        ...
    }
  # module.reporting.aws_security_group_rule.reporting_ingress_bi will be created
  # module.reporting.aws_iam_role_policy.etl_s3 will be updated in-place
  # module.reporting.aws_db_parameter_group.reporting will be updated in-place
  # module.reporting.aws_s3_bucket_server_side_encryption_configuration.exports will be destroyed

Plan: 2 to add, 2 to change, 2 to destroy.

## Input: environment_context
Production AWS account (eu-west-2) for Brindle Analytics. reporting-db holds 410 GB of customer reporting data and is read by the dashboard service and nightly ETL. The exports bucket holds customer CSV exports. PR author wants to standardise naming and let the new BI vendor connect. Change window: Thursday 20:00–22:00 UTC.

## Output
### 1. Verdict
**No-go.** The plan destroys and recreates the production reporting database with `skip_final_snapshot = true`, which would delete 410 GB of customer data with no backup, and the same PR opens Postgres to the internet.

### 2. Plan summary
- Create: 1 (`aws_security_group_rule.reporting_ingress_bi`)
- Update in place: 2 (`aws_iam_role_policy.etl_s3`, `aws_db_parameter_group.reporting`)
- Replace: 1, `module.reporting.aws_db_instance.reporting` (identifier change forces replacement)
- Destroy: 1, `module.reporting.aws_s3_bucket_server_side_encryption_configuration.exports`

That matches the plan line: 2 to add (1 create + 1 replacement), 2 to change, 2 to destroy (1 replacement + 1 destroy).

### 3. Risk table

| Resource | Change | Risk | Severity | Why | Mitigation |
|---|---|---|---|---|---|
| aws_db_instance.reporting | Replace | Data loss | High | Stateful; `skip_final_snapshot = true` means no snapshot on destroy | Revert the identifier change; rename later via snapshot-restore with a cutover plan |
| aws_db_instance.reporting | Replace | Downtime | High | Dashboards and ETL lose their endpoint; new hostname breaks existing connection strings | Keep the current identifier |
| aws_security_group_rule.reporting_ingress_bi | Create | Security | High | Port 5432 open to 0.0.0.0/0 on a customer-data database | Restrict to the BI vendor's published CIDRs or use a private connection |
| aws_iam_role_policy.etl_s3 | Update | Security | High | `s3:*` on `*` lets ETL read, delete or change policy on every bucket in the account | Restore the scoped actions and resource |
| aws_s3_bucket_server_side_encryption_configuration.exports | Destroy | Security | Med | New customer exports would no longer use the KMS key | Keep the resource; if moving it, use a `moved` block |
| aws_db_parameter_group.reporting | Update | Downtime | Low | Change not shown in the diff | Check which parameters change and whether they need a reboot |

### 4. Security findings
- **Public exposure:** `modules/reporting/main.tf:46`, `cidr_blocks = ["0.0.0.0/0"]` on port 5432. The TODO confirms this was meant to be temporary.
- **Wildcard IAM:** `modules/reporting/main.tf:68–69`, `actions = ["s3:*"]`, `resources = ["*"]`.
- **Encryption removed:** old lines 80–91 deleted. Existing objects stay encrypted; new objects fall back to the bucket default (SSE-S3), so you lose the customer-managed KMS key and its audit trail. Verify the bucket's default in the provider docs and console.
- **No final snapshot:** `skip_final_snapshot = true` (line 17) is unsafe on any production database.

### 5. Cost impact
Roughly neutral month to month: same instance class and storage. Short-term, if the replacement ran, you'd pay for a restore and any cross-AZ data transfer while rebuilding. That is likely under $100, but the real cost is the data loss. Data egress to the BI vendor will add cost; size it after the vendor confirms query volume.

### 6. PR comments
- `modules/reporting/main.tf:12 - Changing identifier forces replacement of reporting-db (410 GB, prod) - keep "reporting-db"; handle naming in a separate migration with a snapshot restore.`
- `modules/reporting/main.tf:17 - skip_final_snapshot = true on prod - set to false, add final_snapshot_identifier, and add lifecycle { prevent_destroy = true }.`
- `modules/reporting/main.tf:46 - 0.0.0.0/0 on 5432 - replace with var.bi_vendor_cidrs and document the source.`
- `modules/reporting/main.tf:68 - s3:* on * - restore ["s3:GetObject","s3:PutObject"] on "${aws_s3_bucket.exports.arn}/*".`
- `modules/reporting/main.tf:89 - Removing SSE config disables KMS default encryption on exports - restore it, or add a moved block if it now lives elsewhere.`

### 7. Apply checklist
**Pre-apply**
- Take a manual snapshot of `reporting-db` and confirm it shows `available`.
- Add `prevent_destroy` to the database, then rerun the plan. It must show 0 to destroy for the database.
- Confirm the parameter group diff and whether the database needs a reboot.
- Get security sign-off on the BI vendor's network access.

**Apply order**
1. IAM and encryption fixes.
2. Security group rule with the restricted CIDRs.
3. Parameter group.

Use a targeted apply only if the reviewed plan matches exactly.

**Post-apply**
- Dashboards load, and the next ETL run succeeds.
- `aws s3api get-bucket-encryption` on the exports bucket shows `aws:kms`.
- No inbound connections from unknown IPs in VPC flow logs over 24 hours.
