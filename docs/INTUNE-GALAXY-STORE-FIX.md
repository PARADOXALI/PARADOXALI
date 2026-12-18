# INTUNE-GALAXY-STORE-FIX.md — Galaxy Store "blocked by your IT admin" on a managed Samsung tablet

**Status:** closed, 17 Dec 2026. Galaxy Store opens on the tablet with no error.
**Scope:** fleet admin (Nexus side). Not part of Stage 0; logged so the fix is reproducible.

## The problem

- Device: Samsung tablet, model `SM-X736B`, enrolled in Intune as Android Enterprise (corporate-owned).
- Symptom: opening Galaxy Store showed *"This app has been blocked by your IT admin"*.
- Cause: on managed Samsung devices Galaxy Store is hidden by default. Adding it in Intune as a system app is not enough; a Knox Service Plugin (KSP) setting has to show it.

## What was done, in order

1. **Added Galaxy Store to Intune as a system app.**
   Apps > All apps > Add > *Android Enterprise system app*
   - Name: `Galaxy Store`
   - Publisher: `Samsung`
   - Package name: `com.sec.android.app.samsungapps`
2. **Assigned it as Required** to the Android device group that contains the tablet.
   Result: still hidden on the tablet.
3. **Created an OEMConfig profile** for Knox Service Plugin, named `KSP - Show Galaxy Store`, assigned to the same group:
   - Application management policies > *Enable application management controls* = `True`
   - *Show Galaxy Store application* = `Show`
4. **The profile failed on the tablet.**
   Device page > Reports > App configuration > `KSP - Show Galaxy Store` = **Error**
   `[12001] doPoliciesIsControlled is missing`
   (OEMConfig profiles report under *App configuration*, not *Device configuration*.)
5. **The fix.** In the same profile (Properties > Configuration settings > Edit):
   - Device-wide policies > *Enable device policy controls* = `true`
   - App update controls > *Application update policy* = `None`
   - Review + save.
6. **Restarted the tablet** so it checked in and picked up the new profile version.
   Result (about 21:00): Galaxy Store is visible and opens with no block message.

## The one-line lesson

Error `[12001] doPoliciesIsControlled is missing` means the device-wide master switch is off. KSP needs *Enable device policy controls* = `true` before any setting under Device-wide policies (including the Galaxy Store one) is accepted.

## Notes

- The device page had no **Sync** button; a restart did the same job.
- *Enable permission controls* was also found set to `true` in the profile. It was not set on purpose and is not part of the fix.
- Any other device in the same group receives this profile too.

## Still open

- Compliance page on the tablet: *Has a compliance policy assigned* = Error (`65001`, Not applicable). Does not affect Galaxy Store. Not investigated.
- Google Play Store on the same tablet: started, not finished.
