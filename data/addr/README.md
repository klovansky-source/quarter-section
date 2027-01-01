# Registered addresses

Address points for Quarter Section's rural address lookup, cut into 0.1 degree tiles (`{x}_{y}.json`, x = floor((longitude + 120) × 10), y = floor((latitude − 49) × 10)). `index.json` lists the tiles and their point counts.

Contains information licensed under the Open Government Licence – Alberta Municipal Data Sharing Partnership (AMDSP). Licence: Open Data Licence Version 1.1 on the AMDSP public download page. Records marked with a security flag are left out, and so is the phone field.

Built with `tools/build_addr.py` from both address sets of the AMDSP full dataset (shapefile version), downloaded 2027-01-01: about 778,000 addresses.
