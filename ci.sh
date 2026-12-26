#!/bin/bash
# latest run: status per job
R=ashwani22052010-code/blue-hoodie-studio; ID=$(gh api repos/$R/actions/runs --jq '.workflow_runs[0].id'); gh api "repos/$R/actions/runs/$ID/jobs?per_page=100" --jq '.jobs[]|[.id,.name,.status,(.conclusion//"-"),.started_at,(.completed_at//"-")]|@tsv'
