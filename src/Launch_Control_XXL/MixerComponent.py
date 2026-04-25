from __future__ import absolute_import, print_function, unicode_literals
from builtins import range
from itertools import zip_longest
from _Framework.Control import ButtonControl, control_list
from _Framework.ChannelStripComponent import ChannelStripComponent as ChannelStripComponentBase
from _Framework.MixerComponent import MixerComponent as MixerComponentBase

class MixerComponent(MixerComponentBase):
    next_sends_button = ButtonControl()
    prev_sends_button = ButtonControl()

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._update_send_buttons()

    def _create_strip(self):
        return ChannelStripComponent(mixer=self)

    def set_send_controls(self, controls):
        self._send_controls = controls
        for index, channel_strip in enumerate(self._channel_strips):
            if self.send_index is None:
                channel_strip.set_send_controls([None])
            else:
                send_controls = [controls.get_button(index, i) for i in range(2)] if controls else [None]
                skipped_sends = [None for _ in range(self.send_index)]
                channel_strip.set_send_controls(skipped_sends + send_controls)

    def set_send_lights(self, lights):
        for index, channel_strip in enumerate(self._channel_strips):
            elements = None
            if lights is not None:
                lights.reset()
                elements = None if self.send_index is None else [lights.get_button(index, i) for i in range(2)]
            channel_strip.send_lights.set_control_element(elements)

    def set_pan_lights(self, lights):
        for strip, light in zip_longest(self._channel_strips, lights or []):
            strip.pan_light.set_control_element(light)

    def _get_send_index(self):
        return super()._get_send_index()

    def _set_send_index(self, index):
        if index is not None and index % 2 > 0:
            index -= 1

        super()._set_send_index(index)
        self._update_send_buttons()

    send_index = property(_get_send_index, _set_send_index)

    def _update_send_buttons(self):
        self.next_sends_button.enabled = self.send_index is not None and self.send_index < self.num_sends - 2
        self.prev_sends_button.enabled = self.send_index is not None and self.send_index > 0
        for channel_strip in self._channel_strips:
            channel_strip.update_send_lights()

    @next_sends_button.pressed
    def next_sends_button(self, _):
        self.send_index = min(self.send_index + 2, self.num_sends - 1)

    @prev_sends_button.pressed
    def prev_sends_button(self, _):
        self.send_index = max(self.send_index - 2, 0)

    def set_track_select_buttons(self, buttons):
        for strip, button in zip_longest(self._channel_strips, buttons or []):
            strip.set_select_button(button)

    def set_solo_buttons(self, buttons):
        for strip, button in zip_longest(self._channel_strips, buttons or []):
            if button:
                button.set_on_off_values('Mixer.SoloOn', 'Mixer.SoloOff')
            strip.set_solo_button(button)

    def set_mute_buttons(self, buttons):
        for strip, button in zip_longest(self._channel_strips, buttons or []):
            if button:
                button.set_on_off_values('Mixer.MuteOn', 'Mixer.MuteOff')
            strip.set_mute_button(button)

    def set_arm_buttons(self, buttons):
        for strip, button in zip_longest(self._channel_strips, buttons or []):
            if button:
                button.set_on_off_values('Mixer.ArmSelected', 'Mixer.ArmUnselected')
            strip.set_arm_button(button)


class ChannelStripComponent(ChannelStripComponentBase):
    send_lights = control_list(
        ButtonControl,
        control_count=2,
        color='Mixer.Sends',
        disabled_color='Mixer.NoTrack'
    )
    pan_light = ButtonControl(color='Mixer.Pans', disabled_color='Mixer.NoTrack')

    def __init__(self, mixer: MixerComponent, *a, **k):
        super().__init__(*a, **k)
        self._mixer = mixer

    def set_track(self, track):
        if track is not None and track.is_foldable and self._select_button is not None:
            self._select_button.set_on_off_values('Mixer.GroupTrackSelected', 'Mixer.GroupTrackUnselected')

        elif self._select_button is not None:
            self._select_button.set_on_off_values('Mixer.TrackSelected', 'Mixer.TrackUnselected')

        super().set_track(track)
        self.update_send_lights()

    def set_select_button(self, button):
        if button:
            button.set_on_off_values('Mixer.TrackSelected', 'Mixer.TrackUnselected')

        super().set_select_button(button)

    def update_send_lights(self):
        track = self.track

        self.pan_light.enabled = bool(track)

        send_index = self._mixer.send_index
        num_sends = self._mixer.num_sends
        for row, light in enumerate(self.send_lights):
            light.enabled = bool(track) and send_index + row < num_sends

    def _select_value(self, value):
        if not self.is_enabled() or not value:
            return

        previous_track = self.song().view.selected_track

        super()._select_value(value)
        track = self._track
        if track is None or track != previous_track:
            return

        if track.is_foldable:
            track.fold_state = not track.fold_state
