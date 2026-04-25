from __future__ import absolute_import, print_function, unicode_literals
from builtins import object
from enum import IntEnum
from _Framework.ButtonElement import Color
from _Framework.Skin import Skin


class ColorBrightness(IntEnum):
    OFF = 0
    LOW = 1
    MID = 2
    HIGH = 3

def make_biled_color(red: ColorBrightness, green: ColorBrightness) -> Color:
    red = max(0, min(3, red))
    green = max(0, min(3, green))
    return Color((green << 4) | red)

class Defaults(object):

    class DefaultButton(object):
        On = Color(127)
        Off = Color(0)
        Disabled = Color(0)


class BiLedColors(object):

    class Mixer(object):
        SoloOn = make_biled_color(ColorBrightness.OFF, ColorBrightness.HIGH)
        SoloOff = make_biled_color(ColorBrightness.OFF, ColorBrightness.LOW)
        MuteOn = make_biled_color(ColorBrightness.MID, ColorBrightness.LOW)
        MuteOff = make_biled_color(ColorBrightness.HIGH, ColorBrightness.MID)
        ArmSelected = make_biled_color(ColorBrightness.HIGH, ColorBrightness.OFF)
        ArmUnselected = make_biled_color(ColorBrightness.LOW, ColorBrightness.OFF)
        GroupTrackSelected = make_biled_color(ColorBrightness.OFF, ColorBrightness.HIGH)
        GroupTrackUnselected = make_biled_color(ColorBrightness.OFF, ColorBrightness.LOW)
        TrackSelected = make_biled_color(ColorBrightness.MID, ColorBrightness.HIGH)
        TrackUnselected = make_biled_color(ColorBrightness.LOW, ColorBrightness.MID)
        NoTrack = make_biled_color(ColorBrightness.OFF, ColorBrightness.OFF)
        Sends = make_biled_color(ColorBrightness.HIGH, ColorBrightness.MID)
        Pans = make_biled_color(ColorBrightness.OFF, ColorBrightness.HIGH)

    class Device(object):
        Parameters = Color(13)
        NoDevice = Color(0)
        BankSelected = Color(15)
        BankUnselected = Color(0)

def make_default_skin():
    return Skin(Defaults)


def make_biled_skin():
    return Skin(BiLedColors)
