#!/bin/bash
# all render jobs of the two newest render runs
R=repos/ashwani22052010-code/blue-hoodie-studio; for ID in $(gh api $R/actions/runs --jq '[.workflow_runs[]|select(.name=="render" and .conclusion!="cancelled")][0:'${1:-2}'][].id'); do gh api "$R/actions/runs/$ID/jobs?per_page=100" --jq '.jobs[]|[.id,.name,.status,(.conclusion//"-"),.started_at,(.completed_at//"-")]|@tsv'; done
