# Garmin Dial Studio

Independent Connect IQ watch-face collections and Edge 540 ride screens, designed through AI-assisted exploration and iteration.

**23 watch faces · 2 Edge 540 data fields · 5 collections**

Click a collection to browse its dials and source. Each app remains independently buildable; no private history, signing keys, or Garmin SDK are included.

## Collections

<table>
<tr>
<td align="center"><a href="collections/43/README.md"><img src="watch-faces/heritage/refined-project/previews/colapinto-43.png" width="156" alt="43"><br><b>43</b><br>7 designs</a></td>
<td align="center"><a href="collections/punch/README.md"><img src="collections/punch/Screens/PAbrigo-Awake.png" width="156" alt="Punch"><br><b>Punch</b><br>5 designs</a></td>
<td align="center"><a href="collections/dots/README.md"><img src="watch-faces/southbound/previews/signal-active.png" width="156" alt="Little Dots"><br><b>Little Dots</b><br>1 designs</a></td>
<td align="center"><a href="collections/other-dials/README.md"><img src="watch-faces/edition-ii/previews/DeepForest-Awake.png" width="156" alt="Other dials"><br><b>Other dials</b><br>10 designs</a></td>
<td align="center"><a href="collections/edge-540/README.md"><img src="edge-540/previews/Edge-540-Actual-MPH-Simulator.png" width="156" alt="Edge 540"><br><b>Edge 540</b><br>2 designs</a></td>
</tr>
</table>

- **[43](collections/43/README.md)**: Franco Colapinto-inspired racing dials. Independent fan designs; not endorsed by any driver or racing team.
- **[Punch](collections/punch/README.md)**: Un homenaje a Punch: five imagined scenes of the young Japanese macaque and his beloved orange plush. Amanecer and Abrigo are original AI-assisted paintings; the other three are code-drawn illustrations. No zoo photographs are included.
- **[Little Dots](collections/dots/README.md)**: Scout & Tilde Signal, the latest companion design, animated on wake. Earlier companion experiments remain private.
- **[Other dials](collections/other-dials/README.md)**: Argentina, mountain, ocean, classic and travel-inspired dials.
- **[Edge 540](collections/edge-540/README.md)**: Full-screen cycling data fields with watts, live and average HR, distance, live and average speed in mph.

## Build

Install the official [Garmin Connect IQ SDK](https://developer.garmin.com/connect-iq/sdk/), Java and the exact device profiles (fenix9pro51mm or edge540). Generate and store your own developer signing key outside the repository.

Open each app's monkey.jungle file in the Connect IQ development tools or compile from that app directory, e.g.:

    monkeyc -f monkey.jungle -d fenix9pro51mm -y /secure/path/developer.der -o face.prg

For Edge, use the edge540 target. Follow its ride setup notes for a single-field profile page. The Edge and Southbound folders include local build scripts. Do not overwrite an existing watch or Edge app without a backup.

## Validation and scope

The earlier collection compiled with SDK 9.2.0. Edition II also compiled; that revision's simulator startup was not verified. Southbound and the final mph Edge builds had separate simulator proofs. Punch compiled previously with SDK 9.2.0, but simulator startup failed; its previews are modeled images. This curated source export has not been independently rebuilt as a whole. Rebuild and test the selected project before installing. Battery life, outdoor contrast and on-device performance are not guaranteed. Preview metrics are illustrative or simulated.

The native Franco static faces use an empty placeholder for an unused shared companion resource. No Haystack branding, older character face assets, Garmin SDK/device assets, activity records, developer signing keys or compiled private PRGs are included. The historical Claude fan-art example is not licensed as downloadable source.

These are independent fan projects; no endorsement by Garmin, Formula 1, a driver or team is implied. Fonts retain their own license notices. Original software is MIT-licensed. See [asset and font notices](ASSET-NOTICES.md) for artwork and third-party terms.
