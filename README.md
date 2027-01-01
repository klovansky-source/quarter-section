# Quarter Section

Alberta land lookup on your phone. Drop a pin, use GPS, or type a legal land description or coordinates, and get a point report from Government of Alberta public map services: land description, county or MD, treaty area, reserves and Métis Settlements within 100 km, wildlife management unit, and registered fur management area.

For planning only. It is not a land survey or a line locate.

The whole app is `index.html`. It is served with GitHub Pages.

## KMZ jobs

The KMZ tab in the header lists every KMZ or KML job kept on the phone (imported files and photo sets sent from the Camera with Open on the map). Tap a job to show its points on the map. Jobs are stored in IndexedDB (`qs.files`) on the phone only.

## Offline maps

In the KMZ tab, Save offline on a job (or Save the area on screen) keeps that area on the phone: Natural Resources Canada's Canada Base Map tiles (Open Government Licence - Canada) to zoom 15, the Government of Alberta layers the report reads, a picture of wells, pipelines and facilities, the hospital list and the last forecast. With no signal the map switches to the Canada map and the land report is answered from the saved data. OpenStreetMap tiles and Esri imagery are not saved, because their terms don't allow it. `sw.js` serves saved tiles and the map library offline.

## Weather

The report shows the forecast at the pin from Open-Meteo (Environment and Climate Change Canada's GEM model). Open-Meteo's free API is for non-commercial use only; a paid app needs an Open-Meteo API subscription.

## Camera

`camera.html` is a GPS field camera. Each photo gets the bearing (true or magnetic), coordinates, GPS accuracy, elevation (HAE), your logo, a label, the job number and the time burned on, plus GPS EXIF tags. Photos stay on the phone (IndexedDB). Selected photos can be opened on the Quarter Section map, saved as a KMZ (photos inside, view direction as a turned arrow and LookAt), or saved as JPGs.

`wmm.js` works out magnetic declination with the World Magnetic Model 2025 (adapted from magvar, MIT). `sw.js` keeps the app's pages on the phone so the camera opens with no signal.


## Registered addresses

The land report, the emergency screen, texted and shared directions and the printed plan show the nearest registered rural address within 800 m of the pin, and typing a blue sign address in the search box goes straight to the registered point when there is one. Addresses come from the Alberta Municipal Data Sharing Partnership full dataset, cut into small tiles under `data/addr` by `tools/build_addr.py`, and are saved with offline areas. Contains information licensed under the Open Government Licence – Alberta Municipal Data Sharing Partnership (AMDSP).
