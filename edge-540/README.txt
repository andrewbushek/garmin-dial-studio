EDGE 540     /     RIDE II     /     MPH
Two full-page Connect IQ data-field previews

Open previews/Edge-540-Ride-II-MPH-Comparison.png on your phone. The side-by-side
view doubles each pixel in both directions. The individual PNGs show the
original 246 × 322 crops from the Garmin simulator.

FUGA 43 RIDE II
The No. 43 car faces right, with a deep navy ground and cyan and magenta
trails. Read current speed first, then watts and live HR. The lower row
shows distance, average speed and average HR. The car number is artwork.

BONE ENDURANCE II
Read distance and watts from the two full-width rows. The two columns
below compare current and activity-average speed and heart rate.
The small checkered mark identifies the distance row.

Both fields are designed for a one-field page in a cycling activity profile.
The Edge handles recording, navigation, sensor pairing and the activity
averages. Smaller slots show fewer readings.

PREVIEW STATUS

Both projects retain their Ride II IDs and specify only edge540. The
Edge 540 device profile was unavailable for the original Ride II build.
This MPH revision was tested on the simulator host described below. This ZIP
contains source, visual proofs and test files only. No PRGs are included.

The exact Edge simulator, on-bike readability, power meter, wrist HR
broadcast, physical buttons and USB installation still need device testing.
The 16-bit test surface checks geometry and rendering. Its colors may
differ on an Edge in daylight.

SIX READINGS

• currentPower in watts. A reported 0 W is valid. Missing or negative power
  shows an em dash. If a sensor reports 0 for a dropout, the field cannot
  distinguish that value from coasting.
• currentHeartRate and averageHeartRate in bpm. Missing or zero HR displays
  an em dash. A valid average may remain after loss of the live reading.
• elapsedDistance in meters, shown in kilometers or miles per distanceUnits.
• currentSpeed and averageSpeed always use mph. The shared MPH badge applies
  to both readings. Divide each Garmin speed in m/s by 0.44704, then round
  to one decimal place. Neither distance nor pace preferences affect speed.
  Missing or negative values show an em dash. A valid 0.0 stays visible.

All six come from Garmin Activity.Info. Both averages use Garmin's session
values directly. There is no synthetic power, smoothing or running average.

VALIDATION

Connect IQ SDK 9.3.1 ran both test builds on the installed fēnix 9 Pro 51 mm
simulator profile. Test-only subclasses used the normal DataField callback
and passed a 246 × 322, 16-bit Garmin drawing surface to the production
onUpdate method. The field crops exclude the host frame, margin and case
marker. Pixel comparisons against the previous 11 cases per design showed
no changes outside the speed numbers and speed unit labels.

Each tests/<design>/controlled folder contains fifteen numbered cases.
00 and 10  All values missing, then timer reset
01 and 02  Changing ride with distance in km and speeds in mph
03         Same ride as 01, now in miles. Speeds remain 19.4 and 16.6 mph.
04 and 05  Valid zero power, then missing power and HR with average retained
06         Four-digit watts and long distance
07 and 08  122 × 62 and 246 × 160 compact layouts
09         Kilometers and mph with unavailable HR and valid zero watts
11 and 12  10 and 5 m/s give 22.4 and 11.2 mph with either 16.1 km or 10.0 mi
13 and 14  Invalid current speed with zero average, then missing average

Each tests/<design>/live folder contains five captures from Garmin's
simulated activity and a log of compute callbacks. These runs used no
injected values. All sample inputs and test wrappers stay outside apps/.

Run python3 tests/verify.py from the extracted folder with Pillow 10 or
newer. It verifies the checksums, app targets and source hashes, compares
each full-size render with the expected pixels from its six readings,
checks compact crops, independently calculates mph from m/s and verifies
the preview pixels against the screenshots. A one-step color tolerance covers simulator quantization.
The test probes are supplied for inspection and are excluded from builds.

BUILD WHEN THE EDGE 540 PROFILE IS AVAILABLE

1. In Garmin SDK Manager, activate Connect IQ 9.3.1 and download Edge 540 /
   540 Solar under Devices, including its fonts. Use your local development
   key. Keep it off shared folders and out of the archive.
2. From the extracted folder, run the following with Python 3.9 or newer.
   python3 build.py --compiler /path/to/sdk/bin/monkeyc --key /path/to/developer.der
   On Windows use py -3 and the path to monkeyc.bat. If monkeyc is already
   on PATH omit --compiler. The builder stops if either Edge build fails.
3. On success open edge540-release/Edge-540-Ride-II-Install.zip. Check
   both PRGs in the Edge 540 simulator before sideloading. See
   docs/Ride-setup.txt for the one-field layout, USB steps, HR and removal.

FILES

apps/                 Complete Monkey C sources and compiled-in artwork
art/                  Original car vector and racing numeral paths
docs/licenses/        Inter and DM Sans licenses
tests/                Test source, checks, captures, logs and metadata
previews/             Native-size PNGs and the phone comparison
SHA256SUMS.txt        Hashes for all other files in the archive

Garmin references
https://developer.garmin.com/connect-iq/device-reference/edge540/
https://developer.garmin.com/connect-iq/connect-iq-basics/getting-started/
https://developer.garmin.com/connect-iq/api-docs/Toybox/Activity/Info.html
https://developer.garmin.com/connect-iq/api-docs/Toybox/System/DeviceSettings.html
