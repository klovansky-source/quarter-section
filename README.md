# Quarter Section

Alberta land lookup on your phone. Drop a pin, use GPS, or type a legal land description or coordinates, and get a point report from Government of Alberta public map services: land description, county or MD, treaty area, reserves and Métis Settlements within 100 km, wildlife management unit, and registered fur management area.

For planning only. It is not a land survey or a line locate.

The whole app is `index.html`. It is served with GitHub Pages.

## KMZ jobs

The KMZ tab in the header lists every KMZ or KML job kept on the phone (imported files and photo sets sent from the Camera with Open on the map). Tap a job to show its points on the map. Jobs are stored in IndexedDB (`qs.files`) on the phone only.

## Camera

`camera.html` is a GPS field camera. Each photo gets the bearing (true or magnetic), coordinates, GPS accuracy, elevation (HAE), your logo, a label, the job number and the time burned on, plus GPS EXIF tags. Photos stay on the phone (IndexedDB). Selected photos can be opened on the Quarter Section map, saved as a KMZ (photos inside, view direction as a turned arrow and LookAt), or saved as JPGs.

`wmm.js` works out magnetic declination with the World Magnetic Model 2025 (adapted from magvar, MIT). `sw.js` keeps the app's pages on the phone so the camera opens with no signal.
