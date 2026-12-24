# Punch

[All collections](../../README.md) · 5 watch faces

Un homenaje a Punch: five imagined scenes of the young Japanese macaque and his beloved orange plush. Amanecer and Abrigo are original AI-assisted paintings; the other three are code-drawn illustrations. No zoo photographs are included.

<table>
<tr>
<td align="center"><a href="Source/PAlba"><img src="Screens/PAlba-Awake.png" width="185" alt="Punch · Amanecer"><br><b>Punch · Amanecer</b></a></td>
<td align="center"><a href="Source/PTinta"><img src="Screens/PTinta-Awake.png" width="185" alt="Punch · Tinta"><br><b>Punch · Tinta</b></a></td>
<td align="center"><a href="Source/PLuna"><img src="Screens/PLuna-Awake.png" width="185" alt="Punch · Luna"><br><b>Punch · Luna</b></a></td>
</tr>
<tr>
<td align="center"><a href="Source/PPaseo"><img src="Screens/PPaseo-Awake.png" width="185" alt="Punch · Paseo"><br><b>Punch · Paseo</b></a></td>
<td align="center"><a href="Source/PAbrigo"><img src="Screens/PAbrigo-Awake.png" width="185" alt="Punch · Abrigo"><br><b>Punch · Abrigo</b></a></td>
<td></td>
</tr>
</table>

Click a dial to open its Connect IQ source project. Native preview values are illustrative, not actual personal activity data.

## Build and validation

All five apps previously compiled with SDK 9.2.0 for fenix9pro51mm. Simulator startup failed even for Garmin sample apps; the images are modeled 466 × 466 dials, not device screenshots. A physical-watch check remains outstanding. Original source, generated resources and font notices are included. Run from this directory:

    python3 -B Source/build.py --sdk /path/to/sdk --key /secure/path/developer.der

Use your own external key. No original signed PRGs are supplied. See [comparison](Comparison.png).
