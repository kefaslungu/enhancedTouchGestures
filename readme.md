# Enhanced Touchscreen Gestures

* Authors: Joseph Lee, Kefas Lungu

This add-on provides additional touchscreen gestures for NVDA, including focus reporting and synth settings ring gestures.

Note: this add-on requires a Windows 10 or 11 touchscreen computer with NVDA installed. Installing and enabling additional touchscreen support add-ons alongside this add-on is not supported and can cause problems with NVDA's touch interaction features.

## Commands

### Available everywhere

* Two finger tripple tap: quits NVDA!
* Three finger flick right: press Tab.
* Three finger flick left: press Shift+Tab.
* Three finger flick down (object mode): read current window.
* Three finger double tap: cycles through speech symbol levels which determine what symbols are spoken.
* Three finger triple tap: toggles screen curtain.
* Four finger tap: cycles through audio ducking modes.
* Four finger double tap: toggle input help mode.
* Four finger flick left: report object with focus.
* Four finger flick right: report current navigator object.
* Four finger flick up: report title of the current window.
* Four finger flick down: report status bar text.

### Edge gestures

NVDA can perform different commands when touch gestures are done on or close to edges of the screen. This requires "Enable edge gestures" setting be enabled from NVDA's touch interaction settings. With edge gestures enabled:

* 2 finger tap from bottom edge: open Start menu.
* 2 finger double tap from bottom edge: open quick settings (Windows+A).
* 2 finger flick down near bottom edge: show desktop.
* 3 finger double tap from bottom edge: open notification center (Windows+N, Windows 11).
* 3 finger triple tap from bottom edge: move to system tray (notification area).
* 4 finger tap from bottom edge: open Task View.
* 4 finger flick right from bottom edge: switch to next virtual desktop.
* 4 finger flick left from bottom edge: switch to previous virtual desktop.

## Synth settings touch mode

You can use this mode to quickly change synthesizer settings such as choosing a voice and changing volume. In this mode, use two finger flick left or right to move between synth settings, two finger flick up and down gestures to change values, and 3 finger flick up and down to change settings in larger increments. This gestures mirrors that of synth settings ring commands on the keyboard.

For a list of changes made between each add-on releases, refer to [changelogs for add-on releases][1] document.

[1]: https://github.com/kefaslungu/enhancedTouchGestures/blob/main/changes.md
