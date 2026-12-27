# Enhanced touch gestures
# A touchscreen global plugin for NVDA
# Copyright 2013-2027 Joseph Lee, Kefas Lungu, released under GPL.
# Implements needed improvements for various touchscreen gestures.

import builtins
from functools import cached_property

import addonHandler
import config
import globalPluginHandler
import inputCore
import keyboardHandler
import scriptHandler
import tones
import touchHandler
import ui
import winUser
import winVersion
import wx
from globalCommands import commands
from logHandler import log
from utils.displayString import DisplayStringStrEnum

# Some add-on messages are exact copies of NVDA Core (call the built-in gettext function).
# Pyright: ignore attribute access issue (builtins._ points to Gettext function in NVDA Core).
nvdaMessage = builtins._  # type: ignore
addonHandler.initTranslation()

# NVDA 2026.2: patch touchHandler.TouchMode enumeration to add synth settings mode.
class TouchMode(DisplayStringStrEnum):
	"""Available touch screen navigation modes."""

	TEXT = "text"
	OBJECT = "object"
	BROWSE = "browse"
	SYNTHSETTINGS = "synthsettings"

	@cached_property
	def _displayStringLabels(self):
		return {
			TouchMode.TEXT: nvdaMessage("text mode"),
			TouchMode.OBJECT: nvdaMessage("object mode"),
			TouchMode.BROWSE: nvdaMessage("browse mode"),
			# Translators: The name of a touch mode.
			TouchMode.SYNTHSETTINGS: _("synth settings mode"),
		}


# Disable the add-on completely if touch support is disabled (hardware or this is portable NVDA).
def touchSupportRequired(cls):
	return globalPluginHandler.GlobalPlugin if not touchHandler.touchSupported() else cls

# For system shortcuts, keyboardInputGesture.fromName will fail on Non Latin layouts,
# We'll just skip the character lookup and pass the virtual key code directly.
def _sendWinShortcut(letter: str) -> None:
	"""Send Windows+letter, whatever the active keyboard layout."""
	keyboardHandler.KeyboardInputGesture(
		[(winUser.VK_LWIN, False)],
		ord(letter.upper()),
		0,
		False,
	).send()


@touchSupportRequired
class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	# Translators: The gestures category for this add-on in input gestures dialog.
	scriptCategory = _("Enhanced Touch Gestures")

	def __init__(self):
		super().__init__()
		# Notify if touch support is off.
		# This is useful if using NVDA on a shared computer.
		if not config.conf["touch"]["enabled"]:
			log.debug("etouch: touch support disabled from NVDA")
			tones.beep(380, 100)
			wx.CallAfter(ui.message, "Touch interaction support is disabled")
		# Add synth settings ring layer by patching touch handler touch mode enumeration.
		touchHandler.TouchMode = TouchMode
		touchHandler.availableTouchModes = [TouchMode.TEXT, TouchMode.OBJECT, TouchMode.SYNTHSETTINGS]

	# Global commands: additional touch commands available everywhere.

	@scriptHandler.script(
		description=commands.script_toggleInputHelp.__doc__,
		gesture="ts:4finger_double_tap",
		speakOnDemand=True,
	)
	def script_toggleInputHelp(self, gesture: inputCore.InputGesture):
		commands.script_toggleInputHelp(gesture)

	@scriptHandler.script(
		description=commands.script_reportCurrentFocus.__doc__,
		gesture="ts:4finger_flickLeft",
		speakOnDemand=True,
	)
	def script_reportCurrentFocus(self, gesture: inputCore.InputGesture):
		commands.script_reportCurrentFocus(gesture)

	@scriptHandler.script(
		description=commands.script_title.__doc__,
		gesture="ts:4finger_flickUp",
		speakOnDemand=True,
	)
	def script_title(self, gesture: inputCore.InputGesture):
		commands.script_title(gesture)

	@scriptHandler.script(
		description=commands.script_reportStatusLine.__doc__,
		gesture="ts:4finger_flickDown",
		speakOnDemand=True,
	)
	def script_reportStatusLine(self, gesture: inputCore.InputGesture):
		commands.script_reportStatusLine(gesture)

	@scriptHandler.script(
		description=commands.script_speakForeground.__doc__,
		gesture="ts(object):3finger_flickDown",
		speakOnDemand=True,
	)
	def script_speakForeground(self, gesture: inputCore.InputGesture):
		commands.script_speakForeground(gesture)

	@scriptHandler.script(
		description=commands.script_navigatorObject_current.__doc__,
		gesture="ts:4finger_flickRight",
		speakOnDemand=True,
	)
	def script_navigatorObject_current(self, gesture: inputCore.InputGesture):
		commands.script_navigatorObject_current(gesture)

	# the following doesn't need speak on demand, skip it.
	# audio ducking mode, cycle speech symbol level, screen curtain toggle, and quit NVDA.

	@scriptHandler.script(
		description=commands.script_cycleAudioDuckingMode.__doc__,
		gesture="ts:4finger_tap",
	)
	def script_audioDuckingMode(self, gesture: inputCore.InputGesture):
		commands.script_cycleAudioDuckingMode(gesture)

	@scriptHandler.script(
		description=commands.script_cycleSpeechSymbolLevel.__doc__,
		gesture="ts:3finger_double_tap",
	)
	def script_speechSymbolLevel(self, gesture: inputCore.InputGesture):
		commands.script_cycleSpeechSymbolLevel(gesture)

	@scriptHandler.script(
		description=commands.script_toggleScreenCurtain.__doc__,
		gesture="ts:3finger_triple_tap",
	)
	def script_toggleScreenCurtain(self, gesture: inputCore.InputGesture):
		commands.script_toggleScreenCurtain(gesture)

	@scriptHandler.script(
		description=commands.script_quit.__doc__,
		gesture="ts:2finger_triple_tap",
	)
	def script_quitNvda(self, gesture: inputCore.InputGesture):
		commands.script_quit(gesture)

	# Press Tab and Shift+Tab.

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Emulates pressing tab on the system keyboard"),
		gesture="ts:3finger_flickRight",
	)
	def script_pressTab(self, gesture: inputCore.InputGesture):
		keyboardHandler.KeyboardInputGesture.fromName("tab").send()

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Emulates pressing shift+tab on the system keyboard"),
		gesture="ts:3finger_flickLeft",
	)
	def script_pressShiftTab(self, gesture: inputCore.InputGesture):
		keyboardHandler.KeyboardInputGesture.fromName("shift+tab").send()

	# Synth settings ring/mode

	@scriptHandler.script(
		description=commands.script_increaseSynthSetting.__doc__,
		gesture="ts(synthsettings):2finger_flickUp",
		speakOnDemand=True,
	)
	def script_prevSynthSettingValue(self, gesture: inputCore.InputGesture):
		commands.script_increaseSynthSetting(gesture)

	@scriptHandler.script(
		description=commands.script_decreaseSynthSetting.__doc__,
		gesture="ts(synthsettings):2finger_flickDown",
		speakOnDemand=True,
	)
	def script_nextSynthSettingValue(self, gesture: inputCore.InputGesture):
		commands.script_decreaseSynthSetting(gesture)

	@scriptHandler.script(
		description=commands.script_nextSynthSetting.__doc__,
		gesture="ts(synthsettings):2finger_flickRight",
		speakOnDemand=True,
	)
	def script_nextSynthSetting(self, gesture: inputCore.InputGesture):
		commands.script_nextSynthSetting(gesture)

	@scriptHandler.script(
		description=commands.script_previousSynthSetting.__doc__,
		gesture="ts(synthsettings):2finger_flickLeft",
		speakOnDemand=True,
	)
	def script_prevSynthSetting(self, gesture: inputCore.InputGesture):
		commands.script_previousSynthSetting(gesture)

	@scriptHandler.script(
		description=commands.script_increaseLargeSynthSetting.__doc__,
		gesture="ts(synthsettings):3finger_flickUp",
		speakOnDemand=True,
	)
	def script_increaseLargeSynthSetting(self, gesture: inputCore.InputGesture):
		commands.script_increaseLargeSynthSetting(gesture)

	@scriptHandler.script(
		description=commands.script_decreaseLargeSynthSetting.__doc__,
		gesture="ts(synthsettings):3finger_flickDown",
		speakOnDemand=True,
	)
	def script_decreaseLargeSynthSetting(self, gesture: inputCore.InputGesture):
		commands.script_decreaseLargeSynthSetting(gesture)

	# windows commands like start and the rest
	# Most of this gestures will work the same regardless of NVDA in use
	# Only differences will be that this ones only work at the bottom, whereas that of windows works everywhere.
	# Not all though, some gestures will not just be the same.
	# See: https://support.microsoft.com/en-us/windows/hardware/input-devices/touch-gestures-for-windows

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Opens the start menu"),
		gesture="ts:2finger_bottom_tap",
	)
	def script_openStart(self, gesture: inputCore.InputGesture):
		keyboardHandler.KeyboardInputGesture.fromName("windows").send()

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Opens Task View"),
		gesture="ts:4finger_bottom_tap",
	)
	def script_openTaskView(self, gesture: inputCore.InputGesture):
		keyboardHandler.KeyboardInputGesture.fromName("windows+tab").send()

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("go to next virtual desktop"),
		gesture="ts:4finger_bottom_flickright",
	)
	def script_nextVirtualDesktop(self, gesture: inputCore.InputGesture):
		keyboardHandler.KeyboardInputGesture.fromName("control+windows+rightArrow").send()

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Go to previous virtual desktop"),
		gesture="ts:4finger_bottom_flickleft",
	)
	def script_previousVirtualDesktop(self, gesture: inputCore.InputGesture):
		keyboardHandler.KeyboardInputGesture.fromName("control+windows+leftArrow").send()

	# The following must use the helper _sendWinShortcut()
	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Opens action center"),
		gesture="ts:2finger_double_bottom_tap",
	)
	def script_quickSettings(self, gesture: inputCore.InputGesture):
		_sendWinShortcut("a")

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Opens the notifications center (Windows 11)"),
		gesture="ts:3finger_double_bottom_tap",
	)
	def script_openNotificationsCenter(self, gesture: inputCore.InputGesture):
		if winVersion.getWinVer() >= winVersion.WIN11:
			_sendWinShortcut("n")

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Shows the desktop"),
		gesture="ts:2finger_bottom_flickdown",
	)
	def script_showDesktop(self, gesture: inputCore.InputGesture):
		_sendWinShortcut("d")

	@scriptHandler.script(
		# Translators: input help message for Enhanced touch Gestures command.
		description=_("Shows the notifications area"),
		gesture="ts:3finger_triple_bottom_tap",
	)
	def script_showNotificationArea(self, gesture: inputCore.InputGesture):
		_sendWinShortcut("b")

