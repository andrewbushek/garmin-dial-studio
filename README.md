# Garmin Dial Studio

Independent Connect IQ watch faces and Edge 540 ride screens. This is a curated source release drawn from original design experiments, not the complete private development history.

## Watch faces
* **Heritage**: Colapinto 43, Colapinto Pit Board, Franco 43 Modern, Franco Apex, Franco Grid 43, Franco Sector 43, Celeste Modern, Celeste Classic and Celeste Condensed.
* **Edition II (sharp typography)**: Celeste Circuit, Celeste Clásico, Deep Forest and Lobo Marino Sur.
* **Southbound**: Patagonia Field, Peniche Tide, Buenos Aires Sector, Parc Fermé and Scout + Tilde Signal.

![Colapinto 43](watch-faces/heritage/refined-project/previews/colapinto-43.png)

## Edge 540

Fuga 43 Ride II and Bone Endurance II: watts, live and average HR, distance, live and average speed. Both speed numbers are mph, regardless of distance units. Run the historical reproducible tests with Python 3 and Pillow: cd edge-540 && python tests/verify.py. The included original test archive used a simulator-host drawing surface; the additional exact Edge 540 simulator image shows the later signed builds.

![Edge simulator proof](edge-540/previews/Edge-540-Actual-MPH-Simulator.png)

## Build

Install the official [Garmin Connect IQ SDK](https://developer.garmin.com/connect-iq/sdk/), Java and the exact device profiles (fenix9pro51mm or edge540). Generate and store your own developer signing key outside the repository.

Open each app's monkey.jungle file in the Connect IQ development tools or compile from that app directory, e.g.:

    monkeyc -f monkey.jungle -d fenix9pro51mm -y /secure/path/developer.der -o face.prg

For Edge, use the edge540 target. Follow its ride setup notes for a single-field profile page. The Edge and Southbound folders include local build scripts. Do not overwrite an existing watch or Edge app without a backup.

## Validation and scope

The earlier collection compiled with SDK 9.2.0. Edition II also compiled; that revision's simulator startup was not verified. Southbound and the final mph Edge builds had separate simulator proofs. This curated source export has not been independently rebuilt as a whole. Rebuild and test the selected project before installing. Battery life, outdoor contrast and on-device performance are not guaranteed. Preview metrics are illustrative or simulated.

The native Franco static faces use an empty placeholder for an unused shared companion resource. No Haystack branding, older character face assets, Garmin SDK/device assets, activity records, developer signing keys or compiled private PRGs are included. The historical Claude fan-art example is not licensed as downloadable source.

These are independent fan projects; no endorsement by Garmin, Formula 1, a driver or team is implied. Fonts retain their own license notices. Original software is MIT-licensed. See [asset and font notices](ASSET-NOTICES.md) for artwork and third-party terms.
