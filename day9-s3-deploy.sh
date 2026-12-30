#!/bin/bash
BUCKET="heet-day9-s3-2026"
FILE="index.html"

echo "<h1>Day 9 Complete! Hosted on Amazon S3 Static Website</h1>" > "$FILE"
aws s3 cp "$FILE" "s3://$BUCKET/$FILE"
echo "Live at: http://$BUCKET.s3-website.ap-south-1.amazonaws.com"
