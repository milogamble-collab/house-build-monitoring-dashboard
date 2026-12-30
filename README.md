# house-build-monitoring-dashboard

A build monitor for 11 Burford Close: costs to date and coming in, planning
applications and council matters, a drawing revision register, an estimated
programme and a live inbox view.

## What is here

- `dashboard/index.html` is the monitor page. It is written for Claude's
  Dashboard artifact type, which supplies `dash`, `d3` and the theme tokens,
  so it does not run as a standalone web page.
- `scripts/build_costs.py` turns the invoice research file into the rows the
  page reads.

## What is not here

The data itself (invoice ledger, planning and complaint records, drawing
register and the research files they are built from) lives in `private/`,
which is ignored by git. This repository is public and that data names
people, amounts and correspondence.
