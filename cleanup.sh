#!/usr/bin/env bash
# Run from the root of your local clone of engzooz/engzooz, then commit and push.
set -e

# 1) Files the new README no longer uses (old header, duplicate header, stray copy of the workflow)
git rm -f "header (1).svg" header.svg snake.yml

# 2) These two are edX *preview* images of the certificate template (watermarked PREVIEW,
#    placeholder signatories "Justine Doe" and "UniversityX"). They are not certificates you were issued,
#    and in a public repo they read as fake credentials. Remove them.
git rm -f "certificate/WhatsApp Image 2025-05-09 at 09.45.34_6765c868.jpg" \
          "certificate/WhatsApp Image 2025-05-09 at 09.45.35_54862219.jpg"

git status --short
echo "Now: git commit -m 'Redesign profile README, add certificate index, remove unused files' && git push"
