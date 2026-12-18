## Input: policy_document
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "S3Access",
      "Effect": "Allow",
      "Action": "s3:*",
      "Resource": "*"
    },
    {
      "Sid": "Logs",
      "Effect": "Allow",
      "Action": ["logs:*"],
      "Resource": "*"
    },
    {
      "Sid": "Deploy",
      "Effect": "Allow",
      "Action": ["iam:PassRole", "lambda:UpdateFunctionCode", "lambda:CreateFunction"],
      "Resource": "*"
    },
    {
      "Sid": "Queue",
      "Effect": "Allow",
      "Action": ["sqs:ReceiveMessage", "sqs:DeleteMessage", "sqs:GetQueueAttributes", "sqs:SendMessage"],
      "Resource": "arn:aws:sqs:eu-west-1:111122223333:thumbnail-jobs"
    }
  ]
}

## Input: intended_purpose
Execution role for the `thumbnail-generator` Lambda. It is triggered by the SQS queue `thumbnail-jobs`, reads original images from `s3://plinth-uploads-prod/originals/`, writes resized images to `s3://plinth-uploads-prod/thumbnails/`, and writes its own logs. The "Deploy" statement was copied from the CI role "to get it working" months ago. CloudTrail shows only s3:GetObject, s3:PutObject, the three SQS receive/delete/attributes calls, and log writes in the last 90 days.

## Input: cloud_provider
AWS, production account 111122223333, region eu-west-1. Used only by the thumbnail-generator Lambda function.

## Output
### 1. Risk rating
**Critical.** The role can pass any role to a new Lambda function it creates, which lets anyone who compromises the function escalate to the most privileged role in the account, and it can read and delete every S3 bucket.

### 2. Findings table

| # | Statement | Issue | Why it is dangerous | Severity | Fix |
|---|---|---|---|---|---|
| 1 | Deploy: `iam:PassRole` + `lambda:CreateFunction` on `*` | Escalation path | Code execution in the function (say, via a malicious image) lets an attacker create a function, pass it an admin role, and run code as admin | Critical | Remove the whole statement; deployment belongs to the CI role |
| 2 | Deploy: `lambda:UpdateFunctionCode` on `*` | Escalation path, unused | Overwrite code of any function in the account, including ones with stronger roles, to steal their credentials | Critical | Remove |
| 3 | S3Access: `s3:*` on `*` | Wildcard action and resource | Read or exfiltrate every bucket, delete objects, or change bucket policies to make data public (`s3:PutBucketPolicy`) | High | `s3:GetObject` on `originals/*`, `s3:PutObject` on `thumbnails/*` only |
| 4 | Logs: `logs:*` on `*` | Wildcard action and resource | Delete or tamper with other services' log groups to hide activity (`logs:DeleteLogGroup`) | Medium | `logs:CreateLogStream` and `logs:PutLogEvents` on this function's log group |
| 5 | Queue: `sqs:SendMessage` | Unused | Lets the function inject jobs into its own queue, allowing loops or job flooding | Low | Remove |
| 6 | All statements | Missing condition | No restriction to the account or bucket owner | Low | Add `s3:ResourceAccount` condition on S3 statements |

### 3. Tightened policy

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadOriginals",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::plinth-uploads-prod/originals/*",
      "Condition": { "StringEquals": { "s3:ResourceAccount": "111122223333" } }
    },
    {
      "Sid": "WriteThumbnails",
      "Effect": "Allow",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::plinth-uploads-prod/thumbnails/*",
      "Condition": { "StringEquals": { "s3:ResourceAccount": "111122223333" } }
    },
    {
      "Sid": "ConsumeQueue",
      "Effect": "Allow",
      "Action": [
        "sqs:ReceiveMessage",
        "sqs:DeleteMessage",
        "sqs:GetQueueAttributes"
      ],
      "Resource": "arn:aws:sqs:eu-west-1:111122223333:thumbnail-jobs"
    },
    {
      "Sid": "WriteOwnLogs",
      "Effect": "Allow",
      "Action": ["logs:CreateLogStream", "logs:PutLogEvents"],
      "Resource": "arn:aws:logs:eu-west-1:111122223333:log-group:/aws/lambda/thumbnail-generator:*"
    }
  ]
}
```

If the bucket uses SSE-KMS with a customer managed key, add `kms:Decrypt` and `kms:GenerateDataKey` on `<kms-key-arn>`. Create the log group in infrastructure code so the role does not need `logs:CreateLogGroup`.

### 4. Change impact
The role loses `iam:PassRole`, all Lambda actions, `sqs:SendMessage`, every S3 action other than GetObject on `originals/` and PutObject on `thumbnails/`, and every Logs action other than writing to its own group. Confirm they are unused:
- **IAM Access Analyzer:** generate a policy from the role's CloudTrail activity for the last 90 days and compare it with the replacement above.
- **CloudTrail Lake query:** filter `userIdentity.arn` for the role's assumed-role sessions and group by `eventSource, eventName` over 90 days. Note that S3 object-level calls appear only if data events are enabled for the bucket.

### 5. Rollout advice
1. Test the new policy on a staging copy of the role with large and unusual image formats.
2. In production, replace the policy during low traffic and watch CloudWatch for `AccessDenied` errors in the function's logs and for failed or retried queue messages, for 7 days.
3. Keep the old policy version for one-click rollback, then delete it after 7 clean days.
4. Separately, review the CI role this was copied from: an unrestricted `iam:PassRole` there carries the same escalation risk.
